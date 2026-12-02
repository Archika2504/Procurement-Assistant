
import json

from .client import client
from .prompts import SYSTEM_PROMPT
from ..tools.definitions import procurement_tools

from ..tools.procurement_tools import (
    get_procurement_request,
    get_all_procurement_requests,
    delete_procurement_request,
    create_procurement_request,
    update_procurement_request,
)

from ..tools.department_tools import (
    create_department,
    get_departments,
    get_department,
    update_department,
    delete_department,
)

from ..tools.vendor_tools import (
    create_vendor,
    get_vendors,
    get_vendor,
    update_vendor,
    delete_vendor,
)

from ..tools.user_tools import (
    create_user,
    get_users,
    get_user,
    update_user,
    delete_user,
)

from ..tools.approval_tools import (
    create_approval,
    get_request_approvals,
    update_approval,
)

from ..tools.quotation_tools import (
    create_quotation,
    get_request_quotations,
    delete_quotation,
)

from ..tools.compliance_tools import check_compliance

from ..tools.calculation_tools import (
    calculate_total_cost,
    calculate_gst,
    calculate_annual_subscription,
    calculate_budget_utilization,
)

from ..tools.summary_tools import get_procurement_summary

from ..rag.rag_service import search_policy


# ==========================================================
# TOOL MAP
# ==========================================================

TOOL_MAP = {
    "get_procurement_request": get_procurement_request,
    "get_all_procurement_requests": get_all_procurement_requests,
    "delete_procurement_request": delete_procurement_request,
    "create_procurement_request": create_procurement_request,
    "update_procurement_request": update_procurement_request,

    "create_department": create_department,
    "get_departments": get_departments,
    "get_department": get_department,
    "update_department": update_department,
    "delete_department": delete_department,

    "create_vendor": create_vendor,
    "get_vendors": get_vendors,
    "get_vendor": get_vendor,
    "update_vendor": update_vendor,
    "delete_vendor": delete_vendor,

    "create_user": create_user,
    "get_users": get_users,
    "get_user": get_user,
    "update_user": update_user,
    "delete_user": delete_user,

    "create_approval": create_approval,
    "get_request_approvals": get_request_approvals,
    "update_approval": update_approval,

    "create_quotation": create_quotation,
    "get_request_quotations": get_request_quotations,
    "delete_quotation": delete_quotation,

    "check_compliance": check_compliance,

    "search_policy": search_policy,

    "calculate_total_cost": calculate_total_cost,
    "calculate_gst": calculate_gst,
    "calculate_annual_subscription": calculate_annual_subscription,
    "calculate_budget_utilization": calculate_budget_utilization,

    "get_procurement_summary": get_procurement_summary,
}


# ==========================================================
# CALCULATION TOOLS
# ==========================================================

CALCULATION_TOOLS = {
    "calculate_total_cost",
    "calculate_gst",
    "calculate_annual_subscription",
    "calculate_budget_utilization",
}


# ==========================================================
# LLM SERVICE
# ==========================================================

def ask_llm(user_message: str, conversation_history: list) -> str:

    user_text = user_message.lower().strip()

    calculation_indicators = [
        "calculate",
        "total cost",
        "total amount",
        "how much",
        "what is the cost",
        "what's the cost",
        "cost of",
        "worth",
        "at ₹",
        "at rs",
        "at rs.",
        "gst",
        "annual cost",
        "annual subscription",
        "budget utilization",
        "percentage of",
    ]

    is_calculation = any(
        phrase in user_text
        for phrase in calculation_indicators
    )
    
    # ------------------------------------------------------
    # SELECT TOOLS
    # ------------------------------------------------------

    if is_calculation:
        available_tools = [
            tool for tool in procurement_tools
            if tool["function"]["name"] in CALCULATION_TOOLS
        ]
        print("\n🧮 CALCULATION MODE")
    else:
        available_tools = procurement_tools

    # ------------------------------------------------------
    # MESSAGES
    # ------------------------------------------------------

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *conversation_history,
        {"role": "user", "content": user_message},
    ]

    # ------------------------------------------------------
    # TOOL LOOP
    # ------------------------------------------------------

    while True:

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=available_tools,
            tool_choice="auto",
        )

        assistant_message = response.choices[0].message

        if not assistant_message.tool_calls:

            final_response = assistant_message.content

            conversation_history.extend([
                {"role": "user", "content": user_message},
                {"role": "assistant", "content": final_response},
            ])

            return final_response

        messages.append(assistant_message)

        for tool_call in assistant_message.tool_calls:

            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments or "{}")

            print(f"\n🔧 TOOL CALLED: {tool_name}")
            print(f"Arguments: {arguments}")

            # --------------------------------------------------
            # PROTECT CALCULATION-ONLY QUESTIONS
            # --------------------------------------------------

            if is_calculation and tool_name not in CALCULATION_TOOLS:

                result = {
                    "success": False,
                    "message": (
                        "This is a calculation-only request. "
                        "Only a calculation tool may be used."
                    ),
                }

            else:

                try:

                    tool_function = TOOL_MAP.get(tool_name)

                    if not tool_function:
                        result = {
                            "success": False,
                            "message": f"Unknown tool: {tool_name}",
                        }

                    else:
                        # IMPORTANT:
                        # Tools now call FastAPI themselves.
                        # No db/session is passed here.
                        result = tool_function(**arguments)

                except Exception as e:

                    result = {
                        "success": False,
                        "message": str(e),
                    }

            # --------------------------------------------------
            # RETURN TOOL RESULT TO LLM
            # --------------------------------------------------

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, default=str),
            })


# ==========================================================
# CHAT
# ==========================================================

def run_chat():

    conversation_history = []

    print("\n====================================")
    print("      PROCUREMENT ASSISTANT")
    print("====================================")
    print("Type 'quit' or 'no' to exit.")
    print("Type 'clear' to clear conversation memory.")
    print("====================================\n")

    while True:

        user_message = input("You: ").strip()

        if not user_message:
            continue

        if user_message.lower() in {"quit", "exit", "bye", "no"}:
            print("\nProcurement Assistant: Goodbye!")
            break

        if user_message.lower() == "clear":
            conversation_history.clear()
            print("\nProcurement Assistant: Conversation memory cleared.\n")
            continue

        try:
            response = ask_llm(
                user_message,
                conversation_history,
            )

            print(f"\nProcurement Assistant: {response}\n")

        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    run_chat()