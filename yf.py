import yfinance as yf

def debt_and_ebitda(ticker:str):
    ticker = yf.Ticker(ticker.upper())
    financials = ticker.financials
    balance_sheet = ticker.balance_sheet


    total_debt = balance_sheet.loc['Total Debt'].iloc[0]
    ebitda = financials.loc['EBITDA'].iloc[0]

    print(f'total debt:{total_debt} \t ebitda:{ebitda}')

def returns(ticker:str):
    ticker = yf.Ticker(ticker.upper())
    historical_data = ticker.history(period="1y",auto_adjust=False, actions=False)
    historical_data.to_csv("nke.csv")


