SOPS = {
    "booking": {
        "keywords": ["book", "appointment", "schedule"],
        "response": "We can help schedule your booking."
    },

    "pricing": {
        "keywords": ["price", "cost", "quote"],
        "response": "Our pricing team will contact you shortly."
    },

    "complaint": {
        "keywords": ["bad", "issue", "complaint"],
        "response": "We are sorry for the inconvenience."
    },

    "after_hours": {
        "keywords": ["late", "closed"],
        "response": "We will respond during working hours."
    }
}


def match_sop(message: str):
    message = message.lower()

    for sop_name, sop_data in SOPS.items():

        for keyword in sop_data["keywords"]:

            if keyword in message:
                return {
                    "sop": sop_name,
                    "response": sop_data["response"]
                }

    return None