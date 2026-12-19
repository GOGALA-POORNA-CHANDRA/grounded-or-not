import string

def normalize(text: str) -> str:
    text = text.strip().lower().rstrip(string.punctuation).rstrip()
    words=text.split()
    text=" ".join(words)
    return text

def check_claim(reference: str,claim: str) -> str:
    sentences=reference.split(".")
    claim=normalize(claim)

    for sentence in sentences:
        if normalize(sentence) == claim:
            return "supported"
    return "not_found"

def check_answer(reference: str,answer: str) -> list:
    sentences =answer.split(".")
    result=[]
    for sentence in sentences:
        sentence=sentence.strip()
        if not sentence:
            continue
        verdict=check_claim(reference,sentence)
        result.append(
            {
                "claim":sentence,
                "verdict":verdict
            }
        )
    return result

if __name__ == "__main__":
    policy = "Customers can return items. Shipping is free."

    supported = "Shipping is free."
    unsupported = "Gift cards are refundable."
    mixed = "Shipping is free. Gift cards are refundable."

    print(check_answer(policy, supported))
    print(check_answer(policy, unsupported))
    print(check_answer(policy, mixed))
