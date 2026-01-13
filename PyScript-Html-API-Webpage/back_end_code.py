# After downloading following Python Packages: Flask, requests in your Python Interpreter
# Then Run this file and in the output you will see the link: "http://127.0.0.1:5000" click on this link

from flask import Flask, render_template, request
from api_request_code import exchange_rates


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def currency_exchange():
    result = None

    if request.method == "POST":
        mode = request.form.get("mode")  # 1 = USD→Other, 0 = Other→USD, 2 = Other→Other
        currency = int(request.form.get("currency"))
        amount = float(request.form.get("amount"))

        if mode == "1":  # USD → Other currencies
            if currency == 1:
                result = f"{amount} USD($) = {amount * exchange_rates['AED']:.2f} AED (UAE Dirham)"
            elif currency == 2:
                result = f"{amount} USD($) = € {amount * exchange_rates['EUR']:.2f} EUR (Euro)"
            elif currency == 3:
                result = f"{amount} USD($) = ₹ {amount * exchange_rates['INR']:.2f} INR (Indian Rupee)"
            elif currency == 4:
                result = f"{amount} USD($) = CA$ {amount * exchange_rates['CAD']:.2f} CAD (Canadian Dollar)"
            elif currency == 5:
                result = f"{amount} USD($) = {amount * exchange_rates['KWD']:.2f} KWD (Kuwaiti Dinar)"
            elif currency == 6:
                result = f"{amount} USD($) = {amount * exchange_rates['GBP']:.2f} GBP (British Pound Sterling)"
            elif currency == 7:
                result = f"{amount} USD($) = {amount * exchange_rates['AUD']:.2f} AUD (Australian Dollar)"
            elif currency == 8:
                result = f"{amount} USD($) = {amount * exchange_rates['BDT']:.2f} BDT (Bangladeshi Taka)"
            elif currency == 9:
                result = f"{amount} USD($) = {amount * exchange_rates['CNY']:.2f} CNY (Chinese Yuan)"
            elif currency == 10:
                result = f"{amount} USD($) = {amount * exchange_rates['JPY']:.2f} JPY (Japanese Yen)"

        elif mode == "0":  # Other currencies → USD
            if currency == 1:
                result = f"{amount} AED (UAE Dirham) = {amount / exchange_rates['AED']:.2f} USD($)"
            elif currency == 2:
                result = f"{amount} EUR (Euro) = {amount / exchange_rates['EUR']:.2f} USD($)"
            elif currency == 3:
                result = f"{amount} INR (Indian Rupee) = {amount / exchange_rates['INR']:.2f} USD($)"
            elif currency == 4:
                result = f"{amount} CAD (Canadian Dollar) = {amount / exchange_rates['CAD']:.2f} USD($)"
            elif currency == 5:
                result = f"{amount} KWD (Kuwaiti Dinar) = {amount / exchange_rates['KWD']:.2f} USD($)"
            elif currency == 6:
                result = f"{amount} GBP (British Pound Sterling) = {amount / exchange_rates['GBP']:.2f} USD($)"
            elif currency == 7:
                result = f"{amount} AUD (Australian Dollar) = {amount / exchange_rates['AUD']:.2f} USD($)"
            elif currency == 8:
                result = f"{amount} BDT (Bangladeshi Taka) = {amount / exchange_rates['BDT']:.2f} USD($)"
            elif currency == 9:
                result = f"{amount} CNY (Chinese Yuan) = {amount / exchange_rates['CNY']:.2f} USD($)"
            elif currency == 10:
                result = f"{amount} JPY (Japanese Yen) = {amount / exchange_rates['JPY']:.2f} USD($)"

        elif mode == "2":  # Other currencies → Other currencies
            target_currency = int(request.form.get("target_currency"))

            source_map = {1: "AED", 2: "EUR", 3: "INR", 4: "CAD", 5: "KWD",
                          6: "GBP", 7: "AUD", 8: "BDT", 9: "CNY", 10: "JPY"}

            currency_name_1 = {1: "AED (UAE Dirham)", 2: "EUR (Euro)", 3: "INR (Indian Rupee)",
            4: "CAD (Canadian Dollar)", 5: "KWD (Kuwaiti Dinar)",
            6: "GBP (British Pound Sterling)", 7: "AUD (Australian Dollar)",
            8: "BDT (Bangladeshi Taka)", 9: "CNY (Chinese Yuan)", 10: "JPY (Japanese Yen)"}

            if (currency in source_map and target_currency in source_map
                    and currency in currency_name_1 and target_currency in currency_name_1):

                src = source_map[currency]
                tgt = source_map[target_currency]
                src_name = currency_name_1[currency]
                tgt_name = currency_name_1[target_currency]

                converted = (amount / exchange_rates[src]) * exchange_rates[tgt]

                result = f"{amount:.2f} {src_name} = {converted:.2f} {tgt_name}"

    return render_template("front_end_script.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
