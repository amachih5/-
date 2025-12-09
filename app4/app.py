import math
import streamlit as st
import pandas as pd
import altair as alt
st.title("Web開発")
st.write("うんこ")
st.write(" #折れ線グラフ")
a = [1, 5, 2, 4, 10]
st.line_chart(a)





pre_cost = 2000 * 1.0E+4


fix_cost = 1000 * 1.0E+4

cost = pre_cost + fix_cost

def calc_earnings(pre_cost):
  earnings = 2.87E+07 * math.log(pre_cost) - 4.44E+08
  return int(earnings)
earnings = calc_earnings(pre_cost)

def calc_profit(earnings, cost):
  profit = earnings - cost
  return int(profit)
profit = calc_profit(earnings, cost)

profit_ratio = int(profit / cost * 100)
list(range(1000, 9001, 1))[:5]
data_ad_cost = list(range(1000, 9001, 1))[:5]
data_earnings = [calc_earnings(pre_cost*1.0E+04) for pre_cost in data_ad_cost]

data_profit = [calc_profit(earnings, ad_cost*1.0E+04 + fix_cost) for earnings, ad_cost in
zip(data_earnings, data_ad_cost)]
data_profit[:5]
max_frofit = max(data_profit)
best_ad_cost = data_ad_cost[data_profit.index(max_frofit)]



st.sidebar.write("＃＃入力フォーム ")
ad_cost = st.sidebar.slider('広告費（万円）', 1000, 9000)*1.0E+04
fix_cost = 1000 * 1.0E+04
cost = ad_cost + fix_cost

st.title("予想収益シミュレーション")
st.write(f"広告宣伝費: {int(ad_cost)}")


col1, col2, col3 = st.columns(3)
col1.metric('費用', f'{int(cost/1.0E+04)}万円')
col1.metric('最適な広告投下費用', f'{best_ad_cost}万円')
col2.metric('予想売上', f'{int(earnings/1.0E+04)}万円')
col3.metric('予想利益', f'{int(profit/1.0E+04)}万円', f'{profit_ratio}%')
col3.metric('予想最大利益', f'{int(max_frofit/1.0E+04)}万円')


df_earnings = pd.DataFrame()
df_earnings['ad_cost'] = data_ad_cost
df_earnings['value'] = data_earnings
df_earnings['indecator'] = '売上'

df_profit = pd.DataFrame()
df_profit['ad_cost'] = data_ad_cost
df_profit['value'] = data_profit
df_profit['indicator'] = '利益'



