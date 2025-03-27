document.addEventListener('DOMContentLoaded', function() {
    fetch('http://127.0.0.1:5000/getLeaderboard', {methods:['GET']})
    .then(response => response.json())
    .then(data => { console.log(data); })
    .catch(error => console.error('Error:', error));
})