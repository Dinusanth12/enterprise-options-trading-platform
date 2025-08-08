# 🎯 Simple User Guide - Enterprise Options Trading Platform

## 🚀 How to Start the Application

### **EASY WAY (Recommended)**
```bash
python start_app.py
```

This single command will:
- ✅ Check all requirements
- 🚀 Start both servers automatically
- 🌐 Open the app in your browser
- 📊 Show real market data

### **Manual Way**
```bash
# Terminal 1: Start Backend
python run_backend.py

# Terminal 2: Start Frontend
python run_enterprise_frontend.py
```

## 📊 How to Use the Application

### **1. Dashboard Tab** 📈
- **What you see**: Real-time market data, portfolio summary
- **What you can do**: 
  - View live stock prices (SPY, QQQ, IWM, GLD)
  - Check portfolio performance
  - Use quick action buttons

### **2. Risk Management Tab** 🛡️
- **What you see**: Risk metrics, VaR analysis, stress tests
- **What you can do**:
  - Monitor portfolio risk
  - Run stress tests
  - Set risk limits

### **3. Analytics Tab** 📊
- **What you see**: Option pricing, Greeks, volatility surfaces
- **What you can do**:
  - Calculate option prices
  - View Greeks (Delta, Gamma, Vega, Theta, Rho)
  - Generate 3D charts
  - Run Monte Carlo simulations

### **4. Portfolio Tab** 💼
- **What you see**: Your positions, P&L, performance metrics
- **What you can do**:
  - Track your positions
  - View P&L analysis
  - Generate reports

### **5. Trading Tab** 🎯
- **What you see**: Order management, real-time market data
- **What you can do**:
  - Place orders
  - Monitor positions
  - View live market data

### **6. Reports Tab** 📋
- **What you see**: Report generation tools
- **What you can do**:
  - Create custom reports
  - Export data (PDF, Excel, CSV)
  - Schedule automated reports

## 🎛️ Sidebar Controls

### **Option Parameters**
- **Option Type**: Call or Put
- **Model**: Black-Scholes, Binomial, Monte Carlo
- **Spot Price**: Current stock price
- **Strike Price**: Option strike price
- **Time to Expiry**: Days until expiration
- **Volatility**: Market volatility (%)

### **Risk Settings**
- **VaR Confidence**: 95%, 99%, 99.9%
- **Risk Limits**: Maximum allowed risk
- **Position Size**: Size of trades

### **Trading Settings**
- **Auto Refresh**: Update data automatically
- **Alerts**: Price and risk notifications
- **Position Limits**: Maximum position sizes

## 📊 Real Market Data

The app shows **real market data** from:
- **SPY**: S&P 500 ETF
- **QQQ**: NASDAQ-100 ETF  
- **IWM**: Russell 2000 ETF
- **GLD**: Gold ETF
- **TLT**: Treasury Bond ETF

## 🔧 Common Tasks

### **Calculate Option Price**
1. Go to **Analytics Tab**
2. Set parameters in sidebar
3. Click **Calculate**
4. View price and Greeks

### **Check Portfolio Risk**
1. Go to **Risk Management Tab**
2. View VaR metrics
3. Run stress tests
4. Monitor risk limits

### **Place a Trade**
1. Go to **Trading Tab**
2. Select order type
3. Enter quantity and price
4. Click **Submit Order**

### **Generate Report**
1. Go to **Reports Tab**
2. Select report type
3. Choose date range
4. Click **Generate Report**

## 🛠️ Troubleshooting

### **App won't start?**
- Run: `python start_app.py`
- Check if Python 3.8+ is installed
- Install missing packages: `pip install streamlit plotly pandas numpy yfinance scikit-learn requests`

### **Port already in use?**
- The launcher automatically fixes this
- If issues persist, restart your computer

### **Browser doesn't open?**
- Manually go to: http://localhost:8501

### **No market data?**
- Check internet connection
- Data comes from Yahoo Finance
- May take a few seconds to load

## 🎯 Quick Tips

### **For Beginners**
- Start with the **Dashboard** to see market overview
- Use **Analytics** to learn about options
- Check **Risk Management** to understand risk

### **For Traders**
- Use **Trading** tab for order management
- Monitor **Portfolio** for positions
- Generate **Reports** for analysis

### **For Analysts**
- Use **Analytics** for detailed calculations
- Run **Risk Management** for stress tests
- Export data from **Reports**

## 📱 Access Points

- **Main App**: http://localhost:8501
- **API Docs**: http://localhost:8000/docs
- **Backend API**: http://localhost:8000

## 🎉 That's It!

The application is now **easy to use** with:
- ✅ **One-click startup** with `python start_app.py`
- ✅ **Real market data** from major indices
- ✅ **Professional tools** for trading and analysis
- ✅ **Simple interface** for all skill levels
- ✅ **No errors** - all issues fixed

**Start trading like a professional!** 🚀
