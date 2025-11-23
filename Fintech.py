<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FinFit: Get Financially Fit - Official Registration</title>
    <style>
        /* CSS Reset and Global Styles */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        /* Poster Green: #4CAF50 (Vibrant Green) */
        :root {
            --primary-green: #4CAF50; 
            --dark-green: #388E3C;
            --black: #000000;
            --white: #FFFFFF;
        }

        body {
            font-family: 'Arial', sans-serif;
            line-height: 1.6;
            background-color: #f0f0f0; /* Light gray background */
            color: #333; /* Dark gray text */
            display: flex;
            justify-content: center;
            align-items: flex-start;
            min-height: 100vh;
            padding: 40px 20px;
        }

        .container {
            max-width: 900px;
            width: 100%;
            background-color: var(--white); /* White content background */
            padding: 40px;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.15);
            border-radius: 8px;
            border-top: 8px solid var(--primary-green); /* Vibrant Green accent border */
        }

        /* Typography and Headings */
        h1 {
            color: var(--black);
            font-size: 3em;
            margin-bottom: 5px;
            text-align: center;
            line-height: 1;
        }

        .subtitle {
            text-align: center;
            font-size: 1.3em;
            color: var(--dark-green);
            font-weight: bold;
            margin-bottom: 30px;
        }

        h2 {
            color: var(--primary-green); 
            font-size: 1.8em;
            border-bottom: 3px solid var(--primary-green);
            padding-bottom: 10px;
            margin-top: 30px;
            margin-bottom: 15px;
        }
        
        h3 {
            color: var(--black);
            margin-top: 15px;
            margin-bottom: 5px;
            font-size: 1.3em;
            font-weight: bold;
        }

        /* List Styling (Topics/Checkmarks) */
        ul.topics-list {
            list-style: none;
            padding-left: 0;
            margin-bottom: 25px;
        }

        ul.topics-list li {
            background: #e8f5e9; /* Lightest green for contrast */
            padding: 12px;
            margin-bottom: 10px;
            border-left: 5px solid var(--dark-green);
            border-radius: 4px;
            font-size: 1.1em;
        }
        
        ul.topics-list li::before {
            content: '✓ ';
            color: var(--primary-green);
            font-weight: bold;
            margin-right: 8px;
        }

        /* Registration Button Styling (High Priority Functionality) */
        .registration-section {
            text-align: center;
            margin-top: 50px;
            padding: 30px 0;
            background-color: #f9f9f9;
            border-radius: 4px;
        }

        .register-button {
            display: inline-block;
            background-color: var(--primary-green); /* Vibrant Green */
            color: var(--white);
            padding: 18px 40px;
            font-size: 1.6em;
            font-weight: 900;
            text-decoration: none;
            border-radius: 10px;
            transition: background-color 0.3s ease, transform 0.1s;
            box-shadow: 0 6px 15px rgba(0, 0, 0, 0.3);
            letter-spacing: 1px;
        }

        .register-button:hover {
            background-color: var(--dark-green); /* Darker Green on hover */
            transform: translateY(-2px);
        }

        .register-button:active {
            transform: translateY(0);
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.2);
        }
        
        /* Speaker and Venue Styles */
        .details-block p {
            margin-bottom: 10px;
            font-size: 1.1em;
        }
        
        .details-block strong {
            color: var(--black);
        }

    </style>
</head>
<body>

    <div class="container">
        
        <h1>FinFit</h1>
        <p class="subtitle">Get Financially Fit</p>

        <div class="registration-section">
            <p style="margin-bottom: 25px; font-size: 1.2em; color: var(--black);">Secure your spot for the essential financial wellness event.</p>
            <a href="finfit.html" class="register-button" target="_blank">
                REGISTER NOW
            </a>
        </div>
        
        <h2> Event Schedule</h2>
        
        <div class="details-block">
            <h3>Date:</h3>
            <p><strong>Wednesday, 18 September 2025</strong></p>
            
            <h3>Time:</h3>
            <p>1:15 PM – 4:20 PM</p>
            
            <h3>Venue:</h3>
            <p><strong>AB-2 Audi 1</strong></p>
            <p>This is a physical (offline) event.</p>
        </div>

        <h2> Key Focus Areas</h2>
        <ul class="topics-list">
            <li>Personal Finance</li>
            <li>Finance x Tech (FinTech)</li>
            <li>Behavioural Finance</li>
            <li>Financial Freedom 101</li>
            <li>Early retirement strategies</li>
        </ul>
        
        <h2> Meet Your Expert</h2>
        <div class="details-block">
            <h3>Mr. Abhishek Kumar Jhawar</h3>
            <p><strong>Title:</strong> AMFI-Registered, Mutual Fund Distributor, Financial Goal Planner, Educator, Entrepreneur.</p>
        </div>
        
        <h2> Organizer Details</h2>
        <div class="details-block">
            <p><strong>Organized by:</strong> Fintech Club VITB</p>
            <p><strong>Event Name:</strong> FinFit: Get Financially Fit</p>
            <p>For inquiries, please contact the Fintech Club VITB.</p>
        </div>

    </div>

</body>
</html>
