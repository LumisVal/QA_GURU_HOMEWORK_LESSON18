clubs_list_schema = {
    "type": "object",
    "required": ["count", "results"],
    "properties": {
        "count": {
            "type": ["integer", "null"]
        },
        "next": {
            "type": ["string", "null"]
        },
        "previous": {
            "type": ["string", "null"]
        },
        "results": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": ["integer", "string"]},
                    "name": {"type": ["string", "null"]},
                    "membership": {"type": ["string", "null"]},
                    "description": {"type": ["string", "null"]}
                },
                "required": ["id"]
            }
        }
    }
}