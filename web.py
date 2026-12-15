from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# Sample travel destinations (featuring local and international options)
DESTINATIONS = [
    {
        "id": 1,
        "name": "Maasai Mara Safari",
        "location": "Narok, Kenya",
        "price": 450,
        "duration": "3 Days / 2 Nights",
        "category": "Wildlife",
        "description": "Experience the Great Migration, luxury tented camps, and guided Big Five game drives."
    },
    {
        "id": 2,
        "name": "Diani Beach Getaway",
        "location": "Kwale, Kenya",
        "price": 320,
        "duration": "4 Days / 3 Nights",
        "category": "Beach",
        "description": "Relax on white sandy beaches, snorkel in coral reefs, and enjoy coastal Swahili cuisine."
    },
    {
        "id": 3,
        "name": "Rusinga Island Retreat",
        "location": "Homa Bay, Kenya",
        "price": 210,
        "duration": "2 Days / 1 Night",
        "category": "Lake",
        "description": "Scenic Lake Victoria views, bird watching, boat rides, and peaceful lakeside lodges."
    },
    {
        "id": 4,
        "name": "Zanzibar Spice & Sea",
        "location": "Zanzibar, Tanzania",
        "price": 580,
        "duration": "5 Days / 4 Nights",
        "category": "Beach",
        "description": "Explore historic Stone Town, aromatic spice farms, and crystal-clear turquoise waters."
    }
]

BOOKINGS = []

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Safari & Beyond | Python Travel Portal</title>
    <style>
        * { box-sizing: border-box; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 0; }
        body { background-color: #f4f7f6; color: #333; line-height: 1.6; }
        header { background: linear-gradient(135deg, #0f4c5c, #1b7a8c); color: white; padding: 2.5rem 1rem; text-align: center; }
        header h1 { font-size: 2.2rem; margin-bottom: 0.5rem; }
        .container { max-width: 1100px; margin: 2rem auto; padding: 0 1rem; }
        
        /* Filter Bar */
        .filters { display: flex; gap: 10px; margin-bottom: 1.5rem; flex-wrap: wrap; }
        .filters a { text-decoration: none; padding: 8px 16px; background: white; color: #0f4c5c; border-radius: 20px; border: 1px solid #0f4c5c; font-weight: 600; font-size: 0.9rem; }
        .filters a.active, .filters a:hover { background: #0f4c5c; color: white; }

        /* Grid Layout */
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1.5rem; }
        .card { background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 4px 10px rgba(0,0,0,0.08); display: flex; flex-direction: column; justify-content: space-between; }
        .card-header { background: #e0f2f1; padding: 1.2rem; border-bottom: 1px solid #cde4e2; }
        .badge { display: inline-block; background: #0f4c5c; color: white; font-size: 0.75rem; padding: 3px 8px; border-radius: 4px; margin-bottom: 6px; }
        .card-body { padding: 1.2rem; }
        .price { font-size: 1.4rem; font-weight: bold; color: #e36414; margin: 10px 0; }
        
        /* Booking Form & Table */
        .section { background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 4px 10px rgba(0,0,0,0.08); margin-top: 2rem; }
        .form-group { margin-bottom: 1rem; }
        label { display: block; font-weight: 600; margin-bottom: 4px; }
        input, select { width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 6px; font-size: 1rem; }
        button { background: #e36414; color: white; border: none; padding: 12px 20px; font-size: 1rem; font-weight: bold; border-radius: 6px; cursor: pointer; width: 100%; }
        button:hover { background: #c8530c; }
        
        table { width: 100%; border-collapse: collapse; margin-top: 1rem; }
        th, td { padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background-color: #0f4c5c; color: white; }
    </style>
</head>
<body>

<header>
    <h1>🌍 Safari & Beyond Travel</h1>
    <p>Explore curated destinations and book your next adventure</p>
</header>

<div class="container">
    <!-- Category Filter -->
    <div class="filters">
        <a href="/" class="{{ 'active' if not selected_cat else '' }}">All Destinations</a>
        <a href="/?category=Wildlife" class="{{ 'active' if selected_cat == 'Wildlife' else '' }}">Wildlife</a>
        <a href="/?category=Beach" class="{{ 'active' if selected_cat == 'Beach' else '' }}">Beach</a>
        <a href="/?category=Lake" class="{{ 'active' if selected_cat == 'Lake' else '' }}">Lake</a>
    </div>

    <!-- Destination Cards -->
    <div class="grid">
        {% for dest in destinations %}
        <div class="card">
            <div>
                <div class="card-header">
                    <span class="badge">{{ dest.category }}</span>
                    <h3>{{ dest.name }}</h3>
                    <small>📍 {{ dest.location }} • ⏱ {{ dest.duration }}</small>
                </div>
                <div class="card-body">
                    <p>{{ dest.description }}</p>
                    <div class="price">${{ dest.price }} <small style="font-size: 0.8rem; color: #666;">/ person</small></div>
                </div>
            </div>
        </div>
        {% endfor %}
    </div>

    <!-- Booking Section -->
    <div class="section">
        <h2>✈️ Book a Trip</h2>
        <form method="POST" action="/book" style="margin-top: 1rem;">
            <div class="grid">
                <div class="form-group">
                    <label>Full Name</label>
                    <input type="text" name="name" placeholder="e.g., Jane Doe" required>
                </div>
                <div class="form-group">
                    <label>Select Destination</label>
                    <select name="destination_id" required>
                        {% for dest in all_destinations %}
                        <option value="{{ dest.id }}">{{ dest.name }} (${{ dest.price }}/person)</option>
                        {% endfor %}
                    </select>
                </div>
                <div class="form-group">
                    <label>Number of Travelers</label>
                    <input type="number" name="guests" min="1" max="20" value="1" required>
                </div>
                <div class="form-group">
                    <label>Travel Date</label>
                    <input type="date" name="date" required>
                </div>
            </div>
            <button type="submit">Confirm Reservation</button>
        </form>
    </div>

    <!-- Confirmed Bookings List -->
    {% if bookings %}
    <div class="section">
        <h2>📋 Confirmed Bookings</h2>
        <table>
            <thead>
                <tr>
                    <th>Traveler</th>
                    <th>Destination</th>
                    <th>Date</th>
                    <th>Guests</th>
                    <th>Total Cost</th>
                </tr>
            </thead>
            <tbody>
                {% for b in bookings %}
                <tr>
                    <td>{{ b.name }}</td>
                    <td>{{ b.destination }}</td>
                    <td>{{ b.date }}</td>
                    <td>{{ b.guests }}</td>
                    <td><strong>${{ b.total }}</strong></td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
    {% endif %}
</div>

</body>
</html>
"""

@app.route("/")
def home():
    category = request.args.get("category")
    if category:
        filtered = [d for d in DESTINATIONS if d["category"].lower() == category.lower()]
    else:
        filtered = DESTINATIONS
    return render_template_string(
        HTML_TEMPLATE,
        destinations=filtered,
        all_destinations=DESTINATIONS,
        selected_cat=category,
        bookings=BOOKINGS
    )

@app.route("/book", methods=["POST"])
def book():
    name = request.form.get("name")
    dest_id = int(request.form.get("destination_id"))
    guests = int(request.form.get("guests"))
    date = request.form.get("date")

    selected_dest = next((d for d in DESTINATIONS if d["id"] == dest_id), None)
    if selected_dest:
        BOOKINGS.append({
            "name": name,
            "destination": selected_dest["name"],
            "date": date,
            "guests": guests,
            "total": selected_dest["price"] * guests
        })
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)