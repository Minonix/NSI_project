document.addEventListener('DOMContentLoaded', function() {
    const reponseButton = document.querySelector('.btn_reponse');

    if (reponseButton) {
        reponseButton.addEventListener('click', function(event) {
            event.preventDefault(); // Empêcher le comportement par défaut du bouton

            const button = this;
            const icon = button.querySelector('.icon');

            // Ajouter la classe pour l'animation
            button.classList.add('animate');

            // Supprimer la classe après l'animation pour pouvoir la rejouer
            setTimeout(() => {
                button.classList.remove('animate');
            }, 1000); // Durée de l'animation
        });
    }

    // Empêcher le retour en arrière
    history.pushState(null, null, location.href);
    window.addEventListener('popstate', function(event) {
        history.pushState(null, null, location.href);
    });
});

function quitGame() {
    console.log("Quitter le jeu"); // Message de débogage
    // Remplacer l'entrée actuelle de l'historique avec index.html
    history.replaceState(null, null, '../index.html');
    // Ajouter une nouvelle entrée à l'historique pour empêcher le retour en arrière
    history.pushState(null, null, '../index.html');
    // Rediriger vers index.html
    window.location.href = '../index.html';
}


