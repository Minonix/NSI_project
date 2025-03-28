document.addEventListener('DOMContentLoaded', function () {
    const leaderboardTableBody = document.querySelector('tbody'); // Sélectionner le corps du tableau

    // Fonction pour remplir le tableau avec les données du leaderboard
    function populateLeaderboard(data) {
        // Vider le tableau avant de le remplir
        leaderboardTableBody.innerHTML = '';

        // Parcourir les données et créer des lignes pour chaque entrée
        Object.entries(data).forEach(([key, value], index) => {
            // Séparer le pseudo et le score
            const a = value.split(':')    ;
            pseudo = a[0];
            score = a[1];

            

            // Créer une nouvelle ligne
            const row = document.createElement('tr');

            // Ajouter les colonnes (position, pseudo, score)
            row.innerHTML = `
                <td>${index + 1}</td>
                <td>${pseudo}</td>
                <td>${score}</td>
            `;

            // Ajouter la ligne au tableau
            leaderboardTableBody.appendChild(row);
        });
    }

    // Récupérer les données du leaderboard depuis l'API Flask
    fetch('http://127.0.0.1:5000/getLeaderboard', { method: 'GET' })
        .then(response => response.json())
        .then(data => {
            console.log('Données reçues :', data);
            populateLeaderboard(data); // Appeler la fonction pour remplir le tableau
        })
        .catch(error => console.error('Erreur lors de la récupération des données :', error));
});