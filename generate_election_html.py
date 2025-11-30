# Election Tracker HTML Generator
# Generates HTML with horizontal lines and tables for Kathmandu constituencies

data = [
    {
        'name': 'Kathmandu-1',
        'rankings': [
            {'politician_name': 'Amit Shrestha', 'votes': 12000, 'party': 'Party A'},
            {'politician_name': 'Bina Karki', 'votes': 11500, 'party': 'Party B'},
            {'politician_name': 'Chandra Lama', 'votes': 9000, 'party': 'Party C'}
        ]
    },
    # ... (add Kathmandu-2 to Kathmandu-10 as in your JS)
]

def generate_table(rankings):
    rows = "".join([
        f"<tr><td>{r['politician_name']}</td><td>{r['votes']}</td><td>{r['party']}</td></tr>"
        for r in rankings
    ])
    return f"""
    <table style='width:100%;border-collapse:collapse;margin-top:10px;'>
      <thead>
        <tr><th>Name</th><th>Votes</th><th>Party</th></tr>
      </thead>
      <tbody>
        {rows}
      </tbody>
    </table>
    """

def generate_html(data):
    cards = "".join([
        f"<div style='margin-bottom:30px;padding:20px;border-radius:8px;background:#fff;box-shadow:0 2px 8px rgba(0,0,0,0.05);'>"
        f"<h2 style='margin-bottom:10px;color:#333;'>{c['name']}</h2>"
        f"<hr style='border:0;border-top:1px solid #eee;margin:10px 0;'>"
        f"{generate_table(c['rankings'])}"
        f"</div>"
        for c in data
    ])
    return f"""
    <!DOCTYPE html>
    <html lang='en'>
    <head>
      <meta charset='UTF-8'>
      <meta name='viewport' content='width=device-width, initial-scale=1.0'>
      <title>Election Tracker App</title>
      <style>
        body {{ font-family: 'Segoe UI', Arial, sans-serif; background: #f8f9fa; margin: 0; padding: 0; }}
        .container {{ max-width: 1200px; margin: 0 auto; padding: 2rem 1rem; }}
        table {{ border: 1px solid #eee; }}
        th, td {{ padding: 8px 12px; border: 1px solid #eee; text-align: left; }}
        th {{ background: #f0f0f0; }}
      </style>
    </head>
    <body>
      <h1 style='text-align:center; font-size:1.7rem; margin-top:2rem; color:#222; font-weight:500;'>Kathmandu Election Tracker</h1>
      <div class='container'>
        {cards}
      </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    with open("election_tracker_generated.html", "w", encoding="utf-8") as f:
        f.write(generate_html(data))
    print("HTML file generated: election_tracker_generated.html")
