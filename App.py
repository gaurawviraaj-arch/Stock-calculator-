import streamlit as st

st.set_page_config(page_title="Stock Risk Calculator", page_icon="📈")

# Optional Sponsor Banner
st.info("🔥 **Welcome!** Use this free tool to calculate your stock profits and protect your capital.")

st.title("📈 Stock Profit & Risk Calculator")

stock = st.text_input("Enter Stock Name (e.g., TATA, RELIANCE)", "TATA")
buy = st.number_input("Enter Buy Price (₹)", min_value=0.0, value=100.0)
sell = st.number_input("Enter Sell Price (₹)", min_value=0.0, value=120.0)
shares = st.number_input("How many shares?", min_value=1, value=10)
capital = st.number_input("Total Trading Capital (₹)", min_value=1.0, value=10000.0)

if st.button("Calculate Trade"):
    invested = buy * shares
    profit = (sell - buy) * shares
    ret = round((profit / invested) * 100, 2)
    
    st.subheader(f"Results for {stock.upper()}")
    st.write(f"**Total Money Invested:** ₹{invested}")
    
    if profit > 0:
        st.success(f"✅ PROFIT: ₹{profit} (+{ret}%)")
    elif profit < 0:
        loss = abs(profit)
        risk_pct = round((loss / capital) * 100, 2)
        st.error(f"❌ LOSS: ₹{loss} ({ret}%)")
        if risk_pct > 2:
            st.warning(f"⚠️ HIGH RISK ALERT: You lost {risk_pct}% of your total capital! Keep losses under 2%.")
    else:
        st.info("➖ BREAK-EVEN: ₹0 Profit/Loss (0%)")
