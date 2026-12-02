
procurement_tools = [

    {
        "type": "function",
        "function": {
            "name": "get_procurement_request",
            "description": "Get a procurement request by its ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "request_id": {
                        "type": "integer",
                        "description": "ID of the procurement request."
                    }
                },
                "required": ["request_id"],
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_all_procurement_requests",
            "description": "Get all procurement requests.",
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "delete_procurement_request",
            "description": "Delete a procurement request by its ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "request_id": {
                        "type": "integer",
                        "description": "ID of the procurement request."
                    }
                },
                "required": ["request_id"],
                "additionalProperties": False
            }
        }
    },

    {
    "type": "function",
    "function": {
        "name": "create_procurement_request",
        "description": "Create a new procurement request with procurement items. An exception may be requested for sole-source or emergency purchases when normal quotation requirements cannot be followed.",
        "parameters": {
            "type": "object",
            "properties": {
                "department_id": {
                    "type": "integer",
                    "description": "Department ID."
                },
                "vendor_id": {
                    "type": ["integer", "null"],
                    "description": "Vendor ID. Can be null if vendor has not yet been selected."
                },
                "business_justification": {
                    "type": "string",
                    "description": "Business reason for the procurement."
                },
                "delivery_timeline": {
                    "type": ["string", "null"],
                    "description": "Expected delivery timeline."
                },
                "exception_type": {
                    "type": ["string", "null"],
                    "enum": [
                        "sole_source",
                        "emergency"
                    ],
                    "description": "Procurement exception type, if applicable."
                },
                "exception_justification": {
                    "type": ["string", "null"],
                    "description": "Written justification explaining why the exception is required."
                },
                "items": {
                    "type": "array",
                    "description": "Items to purchase.",
                    "items": {
                        "type": "object",
                        "properties": {
                            "item_name": {
                                "type": "string"
                            },
                            "quantity": {
                                "type": "integer"
                            },
                            "unit_price": {
                                "type": "number"
                            }
                        },
                        "required": [
                            "item_name",
                            "quantity",
                            "unit_price"
                        ],
                        "additionalProperties": False
                    }
                }
            },
            "required": [
                "department_id",
                "vendor_id",
                "business_justification",
                "delivery_timeline",
                "items",
                "exception_type",
                "exception_justification"
            ],
            "additionalProperties": False
        }
    }
},

{
    "type": "function",
    "function": {
        "name": "update_procurement_request",
        "description": "Update an existing procurement request, including vendor, justification, items, or procurement exception information.",
        "parameters": {
            "type": "object",
            "properties": {
                "request_id": {
                    "type": "integer",
                    "description": "ID of the procurement request."
                },
                "department_id": {
                    "type": "integer",
                    "description": "Department ID."
                },
                "vendor_id": {
                    "type": ["integer", "null"],
                    "description": "Vendor ID."
                },
                "business_justification": {
                    "type": "string",
                    "description": "Business reason for the procurement."
                },
                "delivery_timeline": {
                    "type": ["string", "null"],
                    "description": "Expected delivery timeline."
                },
                "exception_type": {
                    "type": ["string", "null"],
                    "enum": [
                        "sole_source",
                        "emergency"
                    ],
                    "description": "Procurement exception type, if applicable."
                },
                "exception_justification": {
                    "type": ["string", "null"],
                    "description": "Written justification explaining why the exception is required."
                },
                "items": {
                    "type": "array",
                    "description": "Updated procurement items.",
                    "items": {
                        "type": "object",
                        "properties": {
                            "item_name": {
                                "type": "string"
                            },
                            "quantity": {
                                "type": "integer"
                            },
                            "unit_price": {
                                "type": "number"
                            }
                        },
                        "required": [
                            "item_name",
                            "quantity",
                            "unit_price"
                        ],
                        "additionalProperties": False
                    }
                }
            },
            "required": [
                "request_id",
                "department_id",
                "vendor_id",
                "business_justification",
                "delivery_timeline",
                "items",
                "exception_type",
                "exception_justification"
            ],
            "additionalProperties": False
        }
    }
},
        {
        "type": "function",
        "function": {
            "name": "create_department",
            "description": "Create a new department.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Name of the department."
                    }
                },
                "required": ["name"],
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_departments",
            "description": "Get a list of all departments.",
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_department",
            "description": "Get details of one department by its ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "department_id": {
                        "type": "integer",
                        "description": "ID of the department."
                    }
                },
                "required": ["department_id"],
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "update_department",
            "description": "Update the name of an existing department.",
            "parameters": {
                "type": "object",
                "properties": {
                    "department_id": {
                        "type": "integer",
                        "description": "ID of the department to update."
                    },
                    "name": {
                        "type": "string",
                        "description": "New name for the department."
                    }
                },
                "required": [
                    "department_id",
                    "name"
                ],
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "delete_department",
            "description": "Delete an existing department by its ID. Only use this when the user explicitly asks to delete the department.",
            "parameters": {
                "type": "object",
                "properties": {
                    "department_id": {
                        "type": "integer",
                        "description": "ID of the department to delete."
                    }
                },
                "required": ["department_id"],
                "additionalProperties": False
            }
        }
    },
        {
        "type": "function",
        "function": {
            "name": "create_vendor",
            "description": "Create a new vendor.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Name of the vendor."
                    },
                    "category": {
                        "type": "string",
                        "description": "Category of the vendor."
                    },
                    "is_approved": {
                        "type": "boolean",
                        "description": "Whether the vendor is approved."
                    }
                },
                "required": [
                    "name",
                    "category",
                    "is_approved"
                ],
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_vendors",
            "description": "Get all vendors.",
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_vendor",
            "description": "Get a vendor by its ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "vendor_id": {
                        "type": "integer",
                        "description": "ID of the vendor."
                    }
                },
                "required": [
                    "vendor_id"
                ],
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "update_vendor",
            "description": "Update an existing vendor.",
            "parameters": {
                "type": "object",
                "properties": {
                    "vendor_id": {
                        "type": "integer",
                        "description": "ID of the vendor."
                    },
                    "name": {
                        "type": "string",
                        "description": "New vendor name."
                    },
                    "category": {
                        "type": "string",
                        "description": "New vendor category."
                    },
                    "is_approved": {
                        "type": "boolean",
                        "description": "Whether the vendor is approved."
                    }
                },
                "required": [
                    "vendor_id",
                    "name",
                    "category",
                    "is_approved"
                ],
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "delete_vendor",
            "description": "Delete a vendor by its ID. Only use this when the user explicitly asks to delete the vendor.",
            "parameters": {
                "type": "object",
                "properties": {
                    "vendor_id": {
                        "type": "integer",
                        "description": "ID of the vendor."
                    }
                },
                "required": [
                    "vendor_id"
                ],
                "additionalProperties": False
            }
        }
    },
        {
        "type": "function",
        "function": {
            "name": "create_approval",
            "description": "Create an approval for a procurement request.",
            "parameters": {
                "type": "object",
                "properties": {
                    "request_id": {
                        "type": "integer",
                        "description": "ID of the procurement request."
                    },
                    "approver_id": {
                        "type": "integer",
                        "description": "ID of the user who will approve the request."
                    },
                    "approval_level": {
                        "type": "string",
                        "description": "Approval level."
                    },
                    "status": {
                        "type": "string",
                        "enum": [
                            "approved",
                            "rejected",
                            "pending"
                        ],
                        "description": "Approval status."
                    },
                    "comment": {
                        "type": ["string", "null"],
                        "description": "Optional approval comment."
                    }
                },
                "required": [
                    "request_id",
                    "approver_id",
                    "approval_level",
                    "status",
                    "comment"
                ],
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_request_approvals",
            "description": "Get all approvals associated with a procurement request.",
            "parameters": {
                "type": "object",
                "properties": {
                    "request_id": {
                        "type": "integer",
                        "description": "ID of the procurement request."
                    }
                },
                "required": [
                    "request_id"
                ],
                "additionalProperties": False
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "update_approval",
            "description": "Update the status and comment of an existing approval.",
            "parameters": {
                "type": "object",
                "properties": {
                    "approval_id": {
                        "type": "integer",
                        "description": "ID of the approval."
                    },
                    "status": {
                        "type": "string",
                        "enum": [
                            "approved",
                            "rejected",
                            "pending"
                        ],
                        "description": "New approval status."
                    },
                    "comment": {
                        "type": ["string", "null"],
                        "description": "Optional approval comment."
                    }
                },
                "required": [
                    "approval_id",
                    "status",
                    "comment"
                ],
                "additionalProperties": False
            }
        }
    },
    {
    "type": "function",
    "function": {
        "name": "check_compliance",
        "description": "Check whether a procurement request complies with procurement rules.",
        "parameters": {
            "type": "object",
            "properties": {
                "request_id": {
                    "type": "integer",
                    "description": "ID of the procurement request to check."
                }
            },
            "required": [
                "request_id"
            ],
            "additionalProperties": False
        }
    }
},
{
    "type": "function",
    "function": {
        "name": "create_user",
        "description": "Create a new user.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "User's full name."
                },
                "email": {
                    "type": "string",
                    "description": "User's email address."
                },
                "department_id": {
                    "type": "integer",
                    "description": "Department ID assigned to the user."
                },
                "role": {
                    "type": "string",
                    "description": "User's role."
                }
            },
            "required": [
                "name",
                "email",
                "department_id",
                "role"
            ],
            "additionalProperties": False
        }
    }
},

{
    "type": "function",
    "function": {
        "name": "get_users",
        "description": "Get all users.",
        "parameters": {
            "type": "object",
            "properties": {},
            "additionalProperties": False
        }
    }
},

{
    "type": "function",
    "function": {
        "name": "get_user",
        "description": "Get a user by their ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {
                    "type": "integer",
                    "description": "ID of the user."
                }
            },
            "required": ["user_id"],
            "additionalProperties": False
        }
    }
},

{
    "type": "function",
    "function": {
        "name": "update_user",
        "description": "Update an existing user.",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {
                    "type": "integer",
                    "description": "ID of the user."
                },
                "name": {
                    "type": "string",
                    "description": "Updated user name."
                },
                "email": {
                    "type": "string",
                    "description": "Updated email."
                },
                "department_id": {
                    "type": "integer",
                    "description": "Updated department ID."
                },
                "role": {
                    "type": "string",
                    "description": "Updated user role."
                }
            },
            "required": [
                "user_id",
                "name",
                "email",
                "department_id",
                "role"
            ],
            "additionalProperties": False
        }
    }
},

{
    "type": "function",
    "function": {
        "name": "delete_user",
        "description": "Delete a user by their ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {
                    "type": "integer",
                    "description": "ID of the user."
                }
            },
            "required": ["user_id"],
            "additionalProperties": False
        }
    }
},
{
    "type": "function",
    "function": {
        "name": "search_policy",
        "description": (
            "Search the company's procurement policy documents "
            "for rules, requirements, approval thresholds, "
            "vendor policies, quotation requirements, "
            "compliance rules, and procurement procedures."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": (
                        "The procurement policy question or "
                        "information to search for."
                    )
                }
            },
            "required": ["query"],
            "additionalProperties": False
        }
    }
},
{
    "type":"function",
    "function":{
        "name":"create_quotation",
        "description":"Create a vendor quotation for a procurement request.",
        "parameters":{
            "type":"object",
            "properties":{
                "request_id":{
                    "type":"integer",
                    "description":"Procurement request ID."
                },
                "vendor_id":{
                    "type":"integer",
                    "description":"Vendor ID providing the quotation."
                },
                "quoted_amount":{
                    "type":"number",
                    "description":"Total amount quoted by the vendor."
                }
            },
            "required":[
                "request_id",
                "vendor_id",
                "quoted_amount"
            ],
            "additionalProperties":False
        }
    }
},
{
    "type":"function",
    "function":{
        "name":"get_request_quotations",
        "description":"Get all quotations for a procurement request.",
        "parameters":{
            "type":"object",
            "properties":{
                "request_id":{
                    "type":"integer",
                    "description":"Procurement request ID."
                }
            },
            "required":["request_id"],
            "additionalProperties":False
        }
    }
},
{
    "type":"function",
    "function":{
        "name":"delete_quotation",
        "description":"Delete a quotation by its ID.",
        "parameters":{
            "type":"object",
            "properties":{
                "quotation_id":{
                    "type":"integer",
                    "description":"Quotation ID."
                }
            },
            "required":["quotation_id"],
            "additionalProperties":False
        }
    }
},
{
    "type": "function",
    "function": {
        "name": "get_procurement_summary",
        "description": (
            "Get a complete summary of a procurement request "
            "including items, total amount, vendor, quotations, "
            "approvals, and compliance status."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "request_id": {
                    "type": "integer",
                    "description": "ID of the procurement request."
                }
            },
            "required": [
                "request_id"
            ],
            "additionalProperties": False
        }
    }
}
]