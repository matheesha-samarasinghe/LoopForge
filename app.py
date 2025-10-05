from flask import Flask, render_template, jsonify

app = Flask(__name__)

locations = [
        {
            "name": "USA",
            "lat": 38,
            "lon": -97,
            "video_url": "static/vid/electrician.mp4",
            "image_url": "/static/img/electrician.png",
            "display_image_url": "/static/img/electrician.png",
            "content": """
                <h4>Solar Storms Impact on Electricians</h4>
                <p>Solar storms can cause geomagnetic induced currents (GICs) that overload power grids.</p>
                <ul>
                    <li>Disrupts electricity supply in urban areas.</li>
                    <li>Risks to transformers and substations.</li>
                </ul>
                <img src="/static/img/usa_power_grid.jpg" alt="USA Power Grid Disruption" style="width:100%; border-radius:4px;">
                <p><strong>Real Impact:</strong> The 1989 Quebec blackout affected 6 million people.</p>
            """,
            "width": 0.4,
            "height": 0.3
        },
        {
            "name": "Norway",
            "lat": 60,
            "lon": 10,
            "video_url": "static/vid/pilot.mp4",
            "image_url": "/static/img/plane.png",
            "display_image_url": "/static/img/pilot.png",
            "content": """
                <h4>Solar Storms Impact on Pilots</h4>
                <p>Solar storms interfere with GPS and radio communications during flights.</p>
                <ul>
                    <li>Navigation errors at high altitudes.</li>
                    <li>Increased radiation exposure for crew.</li>
                </ul>
                <img src="/static/img/norway_flight.jpg" alt="Norway Flight Disruption" style="width:100%; border-radius:4px;">
                <p><strong>Real Impact:</strong> Pilots reroute over polar regions to avoid auroral interference.</p>
            """,
            "width": 0.4,
            "height": 0.3
        },
        {
            "name": "Malaysia",
            "lat": 7,
            "lon": 80,
            "video_url": "static/vid/farmer.mp4",
            "image_url": "/static/img/farmer.png",
            "display_image_url": "/static/img/farmer.png",
            "content": """
                <h4>Solar Storms Impact on Farmers</h4>
                <p>Solar storms disrupt satellite imagery used for crop monitoring and irrigation.</p>
                <ul>
                    <li>GPS failures in precision farming.</li>
                    <li>Weather forecasting inaccuracies.</li>
                </ul>
                <img src="/static/img/malaysia_farm_satellite.jpg" alt="Malaysia Farm Satellite" style="width:100%; border-radius:4px;">
                <p><strong>Real Impact:</strong> Delays in harvesting rice crops in equatorial regions.</p>
            """,
            "width": 0.4,
            "height": 0.3
        },
        {
            "name": "Arctic",
            "lat": 80,
            "lon": 0,
            "video_url": "static/vid/photographer.mp4",
            "image_url": "/static/img/photographer.png",
            "display_image_url": "/static/img/photographer.png",
            "content": """
                <h4>Solar Storms Impact on Photographers</h4>
                <p>Solar storms create spectacular auroras but disrupt cameras and equipment.</p>
                <ul>
                    <li>Camera sensors overwhelmed by charged particles.</li>
                    <li>Power failures in remote Arctic camps.</li>
                </ul>
                <img src="/static/img/arctic_aurora_photo.jpg" alt="Arctic Aurora Photography" style="width:100%; border-radius:4px;">
                <p><strong>Real Impact:</strong> Photographers capture the Northern Lights during geomagnetic storms.</p>
            """,
            "width": 0.2,
            "height": 0.3
        },
        {
            "name": "Space",
            "lat": 0,
            "lon": 0,
            "video_url": "static/vid/iss.mp4",
            "altitude": 0.3,
            "image_url": "/static/img/iss.png",
            "display_image_url": "/static/img/astronaut1.png",
            "content": """
                <h4>Solar Storms Impact on Astronauts</h4>
                <p>Solar storms increase radiation levels on the ISS, forcing shelter protocols.</p>
                <ul>
                    <li>Radiation doses up to 1 rem per event.</li>
                    <li>Communications blackouts with Earth.</li>
                </ul>
                <img src="/static/img/space_radiation_iss.jpg" alt="ISS Radiation Shielding" style="width:100%; border-radius:4px;">
                <p><strong>Real Impact:</strong> Astronauts retreat to shielded areas during solar flares.</p>
            """,
            "width": 0.45,
            "height": 0.45
        }
    ]


    
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/globe')
def globe():
    return render_template('globe.html')

@app.route('/locations')
def get_locations():
    return jsonify(locations)

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
