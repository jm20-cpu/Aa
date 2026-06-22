from flask import Flask, request
from collections import Counter

app = Flask(__name__)

SUITS = ["H", "D", "C", "S"]
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        entered = request.form.get("cards", "").upper()

        cards = [
            card.strip()
            for card in entered.split(",")
            if card.strip()
        ]

        deck = [rank + suit for suit in SUITS for rank in RANKS]

        valid_cards = []
        invalid_cards = []

        for card in cards:
            if card in deck:
                valid_cards.append(card)
            else:
                invalid_cards.append(card)

        remaining_deck = [
            card for card in deck
            if card not in valid_cards
        ]

        result += "<h2>Results</h2>"

        result += f"""
        <p><b>Known Cards:</b><br>
        {', '.join(valid_cards) if valid_cards else 'None'}
        </p>
        """

        if invalid_cards:
            result += f"""
            <p style='color:red;'>
            Invalid Cards:
            {', '.join(invalid_cards)}
            </p>
            """

        result += f"""
        <p>
        <b>Cards Remaining:</b>
        {len(remaining_deck)}
        </p>
        """

        rank_counter = Counter()

        for card in remaining_deck:
            rank = card[:-1]
            rank_counter[rank] += 1

        result += """
        <table>
        <tr>
            <th>Rank</th>
            <th>Remaining</th>
            <th>Probability</th>
        </tr>
        """

        for rank in RANKS:

            count = rank_counter[rank]

            probability = (
                count / len(remaining_deck) * 100
                if len(remaining_deck) > 0
                else 0
            )

            result += f"""
            <tr>
                <td>{rank}</td>
                <td>{count}</td>
                <td>{probability:.2f}%</td>
            </tr>
            """

        result += "</table>"

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Card Probability Helper</title>

        <style>

        body {{
            background: #111;
            color: white;
            font-family: Arial, sans-serif;
            text-align: center;
            padding: 20px;
        }}

        h1 {{
            font-size: 48px;
        }}

        h2 {{
            font-size: 36px;
        }}

        p {{
            font-size: 28px;
        }}

        input[type=text] {{
            width: 90%;
            max-width: 800px;
            font-size: 30px;
            padding: 15px;
            border-radius: 10px;
        }}

        input[type=submit] {{
            font-size: 30px;
            padding: 15px 40px;
            margin-top: 20px;
            border-radius: 10px;
            cursor: pointer;
        }}

        table {{
            margin: auto;
            border-collapse: collapse;
            width: 95%;
            margin-top: 20px;
        }}

        th {{
            background: green;
            color: white;
            font-size: 28px;
            padding: 15px;
        }}

        td {{
            border: 1px solid #555;
            font-size: 26px;
            padding: 12px;
        }}

        </style>
    </head>

    <body>

        <h1>♠ Card Probability Helper ♥</h1>

        <p>
        Enter cards separated by commas.
        Example:
        AH, KD, 10S, 7C
        </p>

        <form method="POST">
            <input
                type="text"
                name="cards"
                placeholder="AH, KD, 10S, 7C"
            >
            <br>
            <input
                type="submit"
                value="Calculate Probabilities"
            >
        </form>

        {result}

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)