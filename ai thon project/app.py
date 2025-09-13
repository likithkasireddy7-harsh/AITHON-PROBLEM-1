from flask import Flask, render_template, request, jsonify
import json
import re

app = Flask(__name__)

# Load campus information
with open('data/campus_info.json', 'r') as f:
    campus_data = json.load(f)

def process_query(query):
    query_lower = query.lower()
    response = "I'm sorry, I didn't understand that. Can you please rephrase your question?"

    # Keyword matching for different categories
    if re.search(r'\b(schedule|class|exam|semester)\b', query_lower):
        response = campus_data['academic_schedules']['description'] + " " + campus_data['academic_schedules']['details']
    elif re.search(r'\b(facility|timing|open|close|library|gym|cafeteria)\b', query_lower):
        timings = campus_data['facility_timings']
        response = f"Facility timings: Library - {timings['library']}, Gym - {timings['gym']}, Cafeteria - {timings['cafeteria']}."
    elif re.search(r'\b(event|upcoming|orientation|fair)\b', query_lower):
        events = campus_data['campus_events']['upcoming']
        response = "Upcoming events: " + ", ".join([f"{e['name']} on {e['date']}: {e['description']}" for e in events])
    elif re.search(r'\b(dining|food|eat|cafeteria|restaurant)\b', query_lower):
        dining = campus_data['dining_services']
        response = dining['description'] + " Locations: " + ", ".join(dining['locations'])
    elif re.search(r'\b(library|book|journal|resource|study)\b', query_lower):
        library = campus_data['library_resources']
        response = library['description'] + " Services: " + ", ".join(library['services'])
    elif re.search(r'\b(admin|admission|registration|fee|procedure)\b', query_lower):
        admin = campus_data['administrative_procedures']
        response = f"Administrative procedures: Admission - {admin['admission']}, Registration - {admin['registration']}, Fees - {admin['fees']}."

    return response

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    bot_response = process_query(user_message)
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True)
