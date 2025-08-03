const express = require('express');
const path = require('path');

const app = express();
const port = 3000;

// Middleware to parse form data from HTML form
app.use(express.urlencoded({ extended: true }));
app.use(express.static('public'));

// Route to handle form submission
app.post('/save', (req, res) => {
    const { username, password } = req.body;

    console.log("Form submitted:", username, password);

    // Send form data to Flask backend
    fetch('http://127.0.0.1:8000/save', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, password })
    })
    .then(response => response.text())
    .then(data => {
        res.send(data); // send Flask response directly to browser
    })
    .catch(error => {
        console.error('Error:', error);
        res.status(500).send('Error saving data');
    });
});

app.listen(port, () => {
    console.log(`✅ Express server running at http://localhost:${port}`);
});
