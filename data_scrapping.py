from langchain_community.document_loaders import WebBaseLoader


def fetchLoanData():
    loader = WebBaseLoader([
        "https://bankofmaharashtra.bank.in/personal-banking/loans/home-loan",
        "https://bankofmaharashtra.bank.in/personal-banking/loans/car-loan",
        "https://bankofmaharashtra.bank.in/pradhan-mantri-awas-yojana-2",
        "https://bankofmaharashtra.bank.in/mahabank-vehicle-loan-scheme-for-two-wheelers-loans",
        "https://bankofmaharashtra.bank.in/educational-loans",
        "https://bankofmaharashtra.bank.in/personal-banking/loans/personal-loan",
        "https://bankofmaharashtra.bank.in/maha-super-housing-loan-scheme-for-construction-acquiring",
        "https://bankofmaharashtra.bank.in/retail-interest-rates",
        "https://bankofmaharashtra.bank.in/maha-super-housing-loan-scheme-for-construction-acquiring"
    ]
    )
    docs = loader.load()
    return docs

