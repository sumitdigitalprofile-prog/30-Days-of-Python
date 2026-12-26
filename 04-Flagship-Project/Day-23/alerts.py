def classify_risk(count):
    if count >= 10:
        return "CRITICAL"
    elif count >= 5:
        return "HIGH"
    elif count >= 3:
        return "MEDIUM"
    else:
        return "LOW"

if __name__ == "__main__":
    print(classify_risk(4))
    print(classify_risk(12))
