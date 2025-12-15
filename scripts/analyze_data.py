def analyze_financials(company_id, api_response):
    pros = []
    cons = []

    data = api_response.get("data", {})

    # 1️⃣ API pros & cons
    pros_cons_list = data.get("prosandcons", [])
    if isinstance(pros_cons_list, list):
        for item in pros_cons_list:
            p = item.get("pros")
            c = item.get("cons")

            if p and isinstance(p, str) and p.upper() != "NULL":
                pros.append(p.strip())

            if c and isinstance(c, str) and c.upper() != "NULL":
                cons.append(c.strip())

    # 2️⃣ Analysis-based rules
    analysis_list = data.get("analysis", [])
    if isinstance(analysis_list, list):
        for row in analysis_list:
            roe = row.get("roe", "")
            sales = row.get("compounded_sales_growth", "")

            if isinstance(roe, str) and "%" in roe:
                try:
                    v = float(roe.split(":")[1].replace("%", "").strip())
                    if v > 15:
                        pros.append(f"Strong ROE performance ({roe})")
                    elif v < 10:
                        cons.append(f"Weak ROE performance ({roe})")
                except:
                    pass

            if isinstance(sales, str) and "%" in sales:
                try:
                    v = float(sales.split(":")[1].replace("%", "").strip())
                    if v < 10:
                        cons.append(f"Low sales growth ({sales})")
                except:
                    pass

    # 3️⃣ PAD to exactly 3 PROS
    fallback_pros = [
        "Company has a stable business model",
        "Company operates in a well-established sector",
        "Company has consistent operational presence"
    ]

    i = 0
    while len(pros) < 3:
        pros.append(fallback_pros[i])
        i += 1

    # 4️⃣ PAD to exactly 3 CONS
    fallback_cons = [
        "Limited publicly available financial indicators",
        "Further detailed financial analysis is required",
        "Performance may vary with market conditions"
    ]

    i = 0
    while len(cons) < 3:
        cons.append(fallback_cons[i])
        i += 1

    return {
        "company_id": company_id,
        "pros": pros[:3],
        "cons": cons[:3]
    }
