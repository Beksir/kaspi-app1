import streamlit as st
import pandas as pd

# ================= 1. 多语言字典 =================
LANGUAGES = {
    "Қазақша": "kk",
    "Русский": "ru",
    "中文": "zh",
    "English": "en"
}

TRANSLATIONS = {
    "kk": {
        "title": "💰 TazaPayda",
        "slogan": "Kaspi сатушыларының табыс сканері - Жоғалған ақшаңызды қайтарыңыз",
        "guide_title": "ℹ️ Excel файлдарын Kaspi-ден қайдан жүктеуге болады?",
        "guide_sales": "1. Сату есебі (Sales Report): Kaspi Pay қосымшасы/веб -> Магазин на Kaspi.kz -> Отчеты -> Отчет по продажам (кезеңді таңдаңыз) -> Скачать Excel",
        "guide_bank": "2. Банк үзіндісі (Выписка): Kaspi Pay -> Мой Банк -> Выписка (кезеңді таңдаңыз) -> Скачать Excel",
        "step1": "### 1. Kaspi есептерін осы жерге салыңыз 👇",
        "up_sales": "📂 Сату есебін жүктеңіз (Отчет по продажам Excel)",
        "up_bank": "📂 Банк үзіндісін жүктеңіз (Выписка по счету Excel)",
        "loading": "Ақшаңызды іздеп жатырмыз...",
        "error_format": "Қате: Файл пішімі дұрыс емес. Kaspi ресми Excel файлын жүктеңіз.",
        "dashboard_title": "📊 Сіздің нақты қаржылық жағдайыңыз",
        "rev": "Жалпы түсім (Айналым)",
        "deductions": "Ұсталған шығындар (Kaspi)",
        "gross": "Тауар құнынсыз табыс",
        "details": "Толық мәлімет: Kaspi комиссиясы {comm} ₸ | Жеткізу {deliv} ₸ | Жарнама {ads} ₸",
        "cost_title": "### 2. Тауардың өзіндік құнын енгізіңіз (Нақты табысты көру үшін)",
        "cost_hint": "Төмендегі кестеге әр тауардың 1 данасының өзіндік құнын (закуп) жазыңыз. Жүйе нақты таза пайданы автоматты түрде есептейді!",
        "col_prod": "Тауар атауы",
        "col_qty": "Сатылған саны",
        "col_cost": "1 дананың құны (₸)",
        "final_net": "👑 НАҚТЫ ТАЗА ПАЙДА (Taza Payda)",
        "trap_title": "🚨 TazaPayda Ескертуі: Баға тұзағы!",
        "trap_desc": "Сіздің <b>{item}</b> тауарыңыз <b>{price} ₸</b> сатылуда. 5000₸ асып кеткендіктен, сізден <b>{delivery} ₸</b> жеткізу құны ұсталды!",
        "trap_advise": "💡 Кеңес: Бағаны <b>4,990 ₸</b>-ға түсіріңіз. Жеткізу құны 231 ₸-ға дейін төмендейді. Әр тапсырыстан ~500 ₸ көбірек пайда көресіз!",
        "no_trap": "✅ Баға тұзағы табылмады. Бәрі жақсы!",
        "rank_title": "🏆 Тауарлар рейтингі",
        "best": "🔥 Ең көп пайда әкелген тауар",
        "worst": "💀 Пайдасыз тауар (Жарнаманы тоқтату ұсынылады)"
    },
    "ru": {
        "title": "💰 TazaPayda",
        "slogan": "Сканер прибыли селлеров Kaspi - Верните свои скрытые убытки",
        "guide_title": "ℹ️ Где скачать Excel файлы в Kaspi?",
        "guide_sales": "1. Отчет по продажам: Kaspi Pay -> Магазин на Kaspi.kz -> Отчеты -> Отчет по продажам (выберите период) -> Скачать Excel",
        "guide_bank": "2. Выписка по счету: Kaspi Pay -> Мой Банк -> Выписка (выберите период) -> Скачать Excel",
        "step1": "### 1. Загрузите отчеты Kaspi сюда 👇",
        "up_sales": "📂 Загрузите Отчет по продажам (Excel)",
        "up_bank": "📂 Загрузите Выписку по счету (Excel)",
        "loading": "Ищем ваши потерянные деньги...",
        "error_format": "Ошибка: Неверный формат файла. Пожалуйста, загрузите официальный Excel от Kaspi.",
        "dashboard_title": "📊 Ваша реальная финансовая картина",
        "rev": "Общая выручка (Оборот)",
        "deductions": "Удержания Kaspi (Комиссии+Доставка+Реклама)",
        "gross": "Прибыль (до вычета себестоимости)",
        "details": "Детали: Комиссия Kaspi {comm} ₸ | Доставка {deliv} ₸ | Реклама {ads} ₸",
        "cost_title": "### 2. Введите себестоимость товаров",
        "cost_hint": "Впишите закупочную цену за 1 шт. в таблицу ниже. Система автоматически рассчитает вашу ЧИСТУЮ ПРИБЫЛЬ!",
        "col_prod": "Наименование товара",
        "col_qty": "Продано (шт)",
        "col_cost": "Себестоимость 1 шт (₸)",
        "final_net": "👑 ЧИСТАЯ ПРИБЫЛЬ (Taza Payda)",
        "trap_title": "🚨 TazaPayda Alert: Ловушка ценообразования!",
        "trap_desc": "Ваш товар <b>{item}</b> продается за <b>{price} ₸</b>. Из-за превышения порога в 5000₸, Kaspi снимает за доставку <b>{delivery} ₸</b>!",
        "trap_advise": "💡 Совет: Снизьте цену до <b>4,990 ₸</b>. Доставка упадет до 231 ₸. Вы будете зарабатывать на ~500 ₸ больше с каждого заказа!",
        "no_trap": "✅ Ценовых ловушек не обнаружено. Отличная стратегия!",
        "rank_title": "🏆 Рейтинг товаров (Кто зарабатывает, а кто сосет кровь)",
        "best": "🔥 Главный кормилец (Увеличьте сток)",
        "worst": "💀 Кровопийца (Отключите рекламу)"
    },
    "zh": {
        "title": "💰 TazaPayda",
        "slogan": "Kaspi 卖家利润体检仪 - 把被吞掉的钱找回来",
        "guide_title": "ℹ️ 去哪里下载这两个 Excel 文件？",
        "guide_sales": "1. 销售明细表: Kaspi Pay 电脑端 -> Магазин на Kaspi.kz -> Отчеты -> Отчет по продажам (选择日期) -> Скачать Excel",
        "guide_bank": "2. 银行流水表: Kaspi Pay 电脑端 -> Мой Банк -> Выписка (选择日期) -> Скачать Excel",
        "step1": "### 1. 拖拽 Kaspi 报表至此 👇",
        "up_sales": "📂 上传 Kaspi 销售明细表 (Sales Report Excel)",
        "up_bank": "📂 上传 Kaspi 银行流水 (Выписка по счету Excel)",
        "loading": "正在用放大镜为您找钱...",
        "error_format": "文件格式无法识别，请确保是 Kaspi 官方下载的 Excel。",
        "dashboard_title": "📊 您的真实财务状况 (一秒看懂盈亏)",
        "rev": "总进账 (流水)",
        "deductions": "被 Kaspi 吞掉的各项杂费",
        "gross": "扣除进货前毛利",
        "details": "杂费明细：Kaspi佣金 {comm} ₸ | 物流费 {deliv} ₸ | 广告费 {ads} ₸",
        "cost_title": "### 2. 录入进货成本，解锁真实纯利 🔓",
        "cost_hint": "在下方表格直接填写每个商品的【单件进货价】，系统将实时为您计算装进口袋的真实利润！",
        "col_prod": "商品名称",
        "col_qty": "卖出数量",
        "col_cost": "单件进货价 (₸)",
        "final_net": "👑 最终真实纯利 (Taza Payda)",
        "trap_title": "🚨 TazaPayda 智能预警：吃钱陷阱！",
        "trap_desc": "商品 <b>{item}</b> 当前售价 <b>{price} ₸</b>。因为超过 5000₸ 门槛，每单被扣运费 <b>{delivery} ₸</b>！",
        "trap_advise": "💡 神操作建议：立即将售价降至 <b>4,990 ₸</b>。运费将瞬间降级到 231 ₸。只要降价，每单多赚近 500 ₸ 纯利！",
        "no_trap": "✅ 暂未发现定价运费陷阱，您的定价策略很健康！",
        "rank_title": "🏆 商品红黑榜",
        "best": "🔥 本期摇钱树 (建议加大库存 & 广告)",
        "worst": "💀 利润吸血鬼 (建议停掉广告)"
    },
    "en": {
        "title": "💰 TazaPayda",
        "slogan": "Kaspi Seller Profit Scanner - Recover your hidden losses",
        "guide_title": "ℹ️ Where to get the Excel files?",
        "guide_sales": "1. Sales Report: Kaspi Pay Web -> Магазин на Kaspi.kz -> Отчеты -> Отчет по продажам -> Скачать Excel",
        "guide_bank": "2. Bank Statement: Kaspi Pay Web -> Мой Банк -> Выписка -> Скачать Excel",
        "step1": "### 1. Upload Kaspi Reports Here 👇",
        "up_sales": "📂 Upload Sales Report (Excel)",
        "up_bank": "📂 Upload Bank Statement (Выписка Excel)",
        "loading": "Scanning for your lost money...",
        "error_format": "Error: Invalid file format. Please upload the official Kaspi Excel.",
        "dashboard_title": "📊 Your Real Financial Snapshot",
        "rev": "Total Revenue",
        "deductions": "Kaspi Deductions (Comm + Delivery + Ads)",
        "gross": "Gross Margin",
        "details": "Details: Commission {comm} ₸ | Delivery {deliv} ₸ | Ads {ads} ₸",
        "cost_title": "### 2. Enter Cost of Goods (COGS)",
        "cost_hint": "Enter the unit cost for each item below. The system will automatically calculate your TRUE NET PROFIT!",
        "col_prod": "Product Name",
        "col_qty": "Qty Sold",
        "col_cost": "Unit Cost (₸)",
        "final_net": "👑 TRUE NET PROFIT (Taza Payda)",
        "trap_title": "🚨 TazaPayda Alert: Pricing Trap!",
        "trap_desc": "Your item <b>{item}</b> is priced at <b>{price} ₸</b>. Crossing the 5000₸ threshold caused a high delivery fee of <b>{delivery} ₸</b>!",
        "trap_advise": "💡 Advice: Drop the price to <b>4,990 ₸</b>. Delivery fee drops to 231 ₸. You'll earn ~500 ₸ MORE per order!",
        "no_trap": "✅ No pricing traps detected. Good job!",
        "rank_title": "🏆 Product Ranking",
        "best": "🔥 Top Earner (Increase Stock)",
        "worst": "💀 Profit Bleeder (Stop Ads)"
    }
}

# ================= 2. 页面与语言配置 =================
st.set_page_config(page_title="TazaPayda", page_icon="💰", layout="centered")

# 侧边栏选择语言
selected_lang_name = st.sidebar.selectbox("🌐 Тілді таңдаңыз / Выберите язык / Select Language", list(LANGUAGES.keys()))
lang = LANGUAGES[selected_lang_name]
t = TRANSLATIONS[lang] # 获取对应语言包

st.markdown("""
    <style>
    .big-font { font-size:35px !important; font-weight: bold; }
    .green-text { color: #28a745 !important; }
    .red-text { color: #dc3545 !important; }
    .alert-box { padding: 20px; border-radius: 10px; background-color: #fff3cd; color: #856404; border: 1px solid #ffeeba; margin-bottom: 20px;}
    .success-box { padding: 20px; border-radius: 10px; background-color: #d4edda; color: #155724; border: 1px solid #c3e6cb; margin-bottom: 20px;}
    .net-profit-box { padding: 25px; border-radius: 15px; background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%); color: white; text-align: center; margin-top: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);}
    </style>
""", unsafe_allow_html=True)

# 标题区
st.title(t["title"])
st.subheader(t["slogan"])

# ================= 3.小白下载指南 (折叠面板) =================
with st.expander(t["guide_title"], expanded=False):
    st.write(t["guide_sales"])
    st.write(t["guide_bank"])

# ================= 4. 文件上传区 =================
st.markdown(t["step1"])
uploaded_sales = st.file_uploader(t["up_sales"], type=['xlsx'])
uploaded_bank = st.file_uploader(t["up_bank"], type=['xlsx'])

if uploaded_sales is not None and uploaded_bank is not None:
    with st.spinner(t["loading"]):
        try:
            # --- 处理数据 (逻辑不变) ---
            sales_df = pd.read_excel(uploaded_sales, sheet_name='Sheet1', header=None)
            header_idx = None
            for i in range(min(20, len(sales_df))):
                if str(sales_df.iloc[i, 0]) == '#':
                    header_idx = i
                    break
                    
            if header_idx is None:
                st.error(t["error_format"])
                st.stop()
                
            sales_df.columns = sales_df.iloc[header_idx].values
            sales_df = sales_df.iloc[header_idx+1:].reset_index(drop=True)
            
            num_cols = ['Сумма операции (т)', 'Комиссия за операции (т)', 'Комиссия Kaspi Pay (т)', 'Стоимость услуги за Kaspi Доставку']
            for col in num_cols:
                if col in sales_df.columns:
                    sales_df[col] = pd.to_numeric(sales_df[col], errors='coerce').fillna(0)
            
            sales_df = sales_df[sales_df['Сумма операции (т)'] > 0]
            
            total_rev = sales_df['Сумма операции (т)'].sum()
            total_comm = abs(sales_df['Комиссия за операции (т)'].sum()) + abs(sales_df.get('Комиссия Kaspi Pay (т)', pd.Series([0])).sum())
            total_delivery = abs(sales_df.get('Стоимость услуги за Kaspi Доставку', pd.Series([0])).sum())
            
            bank_df = pd.read_excel(uploaded_bank, sheet_name='Восстановл_Лист1', header=None)
            bank_header_idx = None
            for i in range(min(20, len(bank_df))):
                if str(bank_df.iloc[i, 0]).startswith('№'):
                    bank_header_idx = i
                    break
            
            total_ads = 0
            if bank_header_idx is not None:
                bank_df.columns = bank_df.iloc[bank_header_idx].values
                bank_df = bank_df.iloc[bank_header_idx+1:].reset_index(drop=True)
                if 'Дебет' in bank_df.columns and 'Назначение платежа' in bank_df.columns:
                    bank_df['Дебет'] = pd.to_numeric(bank_df['Дебет'], errors='coerce').fillna(0)
                    ads_df = bank_df[bank_df['Назначение платежа'].astype(str).str.contains('Оплата рекламных услуг|реклам', na=False, case=False)]
                    total_ads = ads_df['Дебет'].sum()

            gross_profit = total_rev - total_comm - total_delivery - total_ads
            
            # --- 渲染毛利 Dashboard ---
            st.markdown("---")
            st.markdown(f"## {t['dashboard_title']}")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"<div style='text-align:center;'><h4>{t['rev']}</h4><p class='big-font'>{total_rev:,.0f} ₸</p></div>", unsafe_allow_html=True)
            with col2:
                deductions = total_comm + total_delivery + total_ads
                st.markdown(f"<div style='text-align:center;'><h4>{t['deductions']}</h4><p class='big-font red-text'>-{deductions:,.0f} ₸</p></div>", unsafe_allow_html=True)
            with col3:
                st.markdown(f"<div style='text-align:center;'><h4>{t['gross']}</h4><p class='big-font green-text'>{gross_profit:,.0f} ₸</p></div>", unsafe_allow_html=True)
            
            st.caption(t["details"].format(comm=f"{total_comm:,.0f}", deliv=f"{total_delivery:,.0f}", ads=f"{total_ads:,.0f}"))
            
            # ================= 5. 交互式录入进货成本 (新增功能) =================
            st.markdown("---")
            st.markdown(t["cost_title"])
            st.info(t["cost_hint"])
            
            # 提取去重后的商品列表
            prod_perf = sales_df.groupby('Детали покупки').agg(
                Revenue=('Сумма операции (т)', 'sum'),
                Qty=('Сумма операции (т)', 'count'),
                Deductions=('Комиссия за операции (т)', lambda x: abs(x.sum())),
                Delivery=('Стоимость услуги за Kaspi Доставку', lambda x: abs(x.sum()))
            ).reset_index()
            
            # 准备给用户编辑的数据表
            edit_df = prod_perf[['Детали покупки', 'Qty']].copy()
            edit_df.rename(columns={'Детали покупки': t['col_prod'], 'Qty': t['col_qty']}, inplace=True)
            edit_df[t['col_cost']] = 0.0 # 默认成本为0，用户修改这列
            
            # 渲染可编辑的表格，允许用户直接在网页上改数字
            edited_data = st.data_editor(edit_df, hide_index=True, use_container_width=True)
            
            # 计算总成本 = 数量 * 单件进货价
            total_cogs = (edited_data[t['col_qty']] * edited_data[t['col_cost']]).sum()
            
            # 计算最终真正纯利
            final_net_profit = gross_profit - total_cogs
            
            # 酷炫展示最终纯利
            st.markdown(f"""
            <div class='net-profit-box'>
                <h2 style='color: white; margin-bottom: 5px;'>{t['final_net']}</h2>
                <p style='font-size: 50px; font-weight: bold; margin: 0;'>{final_net_profit:,.0f} ₸</p>
                <p style='margin-top: 10px; opacity: 0.8;'>已扣除所有 Kaspi 杂费与您的进货成本</p>
            </div>
            """, unsafe_allow_html=True)


            # --- 智能预警：阶梯运费陷阱 ---
            st.markdown("---")
            st.markdown(f"## {t['trap_title']}")
            
            trap_item = sales_df[(sales_df['Сумма операции (т)'] > 5000) & (sales_df['Сумма операции (т)'] <= 5300)]
            if not trap_item.empty:
                item_name = trap_item.iloc[0]['Детали покупки']
                current_price = trap_item.iloc[0]['Сумма операции (т)']
                current_delivery = abs(trap_item.iloc[0]['Стоимость услуги за Kaspi Доставку'])
                
                if current_delivery > 500:
                    desc = t["trap_desc"].format(item=item_name, price=f"{current_price:,.0f}", delivery=f"{current_delivery:,.0f}")
                    advise = t["trap_advise"]
                    st.markdown(f"""
                    <div class='alert-box'>
                        <p>{desc}</p>
                        <h4>{advise}</h4>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.success(t["no_trap"])

            # --- 智能红黑榜 ---
            st.markdown("---")
            st.markdown(f"## {t['rank_title']}")
            
            prod_perf['Net'] = prod_perf['Revenue'] - prod_perf['Deductions'] - prod_perf['Delivery']
            prod_perf = prod_perf.sort_values(by='Net', ascending=False)
            
            best = prod_perf.iloc[0]
            worst = prod_perf.iloc[-1]
            
            st.markdown(f"""
            <div class='success-box'>
                <h3>{t['best']}</h3>
                <p><b>{best['Детали покупки']}</b><br>
                {best['Qty']} шт -> <b>{best['Net']:,.0f} ₸</b></p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class='alert-box' style='background-color: #f8d7da; color: #721c24; border-color: #f5c6cb;'>
                <h3>{t['worst']}</h3>
                <p><b>{worst['Детали покупки']}</b><br>
                {worst['Qty']} шт -> <b>{worst['Net']:,.0f} ₸</b></p>
            </div>
            """, unsafe_allow_html=True)

        except Exception as e:
            st.error(t["error_format"])