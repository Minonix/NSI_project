document.addEventListener('DOMContentLoaded', function() {
    const joinButton = document.getElementById("btn-join");
    const hostButton = document.getElementById("btn-host");
    const lunchContainer = document.getElementById("lunch-Form");

    joinButton.addEventListener('click', function(event) {
        // Empêcher le comportement par défaut du bouton
        event.preventDefault();

        // Sélectionner l'élément à changer de classe
        const elementToChange = document.getElementById("join-form");
        
        // Vérifier si l'élément existe
        if (elementToChange) {
            // Ajouter une transition progressive pour masquer le lunchContainer
            lunchContainer.classList.remove("transition");
            lunchContainer.classList.add("transition-hidden");

            // Faire patienter le programme pendant 300 millisecondes pour la transition de disparition
            setTimeout(function() {
                lunchContainer.classList.add("display-none");

                // Retirer la classe display-none pour l'élément à afficher
                elementToChange.classList.remove("display-none");

                // Ajouter une transition progressive pour afficher l'élément
                setTimeout(function() {
                    elementToChange.classList.remove("transition-hidden");
                    elementToChange.classList.add("transition");
                }, 10); // Petit délai pour permettre le reflow
            }, 300); // Durée de la transition de disparition
        } else {
            console.log("Element not found");
        }

        // Exécuter d'autres actions spécifiques
        console.log("Bouton join cliqué");
    });

    hostButton.addEventListener('click', function(event) {
        // Empêcher le comportement par défaut du bouton
        event.preventDefault();

        // Sélectionner l'élément à changer de classe
        const elementToChange = document.getElementById("host-form");
        
        // Vérifier si l'élément existe
        if (elementToChange) {
            // Ajouter une transition progressive pour masquer le lunchContainer
            lunchContainer.classList.remove("transition");
            lunchContainer.classList.add("transition-hidden");

            // Faire patienter le programme pendant 300 millisecondes pour la transition de disparition
            setTimeout(function() {
                lunchContainer.classList.add("display-none");

                // Retirer la classe display-none pour l'élément à afficher
                elementToChange.classList.remove("display-none");

                // Ajouter une transition progressive pour afficher l'élément
                setTimeout(function() {
                    elementToChange.classList.remove("transition-hidden");
                    elementToChange.classList.add("transition");
                }, 10); // Petit délai pour permettre le reflow
            }, 300); // Durée de la transition de disparition
        } else {
            console.log("Element not found");
        }

        // Exécuter d'autres actions spécifiques
        console.log("Bouton host cliqué");
    });
});

// Fonction pour récupérer les valeurs du formulaire et créer une partie
function create_game() {
    // Empêcher le comportement par défaut du formulaire
    event.preventDefault();

    // Récupérer les valeurs des champs du formulaire
    const pseudo = document.getElementById("name").value;
    const theme = document.getElementById("theme").value;
    const nbQuestion = document.getElementById("nb_question").value;
    const difficulte = document.getElementById("difficulte").value;

    // Afficher les valeurs dans la console (ou faire autre chose avec)
    console.log("Pseudo:", pseudo);
    console.log("Thème:", theme);
    console.log("Nombre de questions:", nbQuestion);
    console.log("Difficulté:", difficulte);
    
    // Stocker les valeurs dans le stockage de session
    sessionStorage.setItem("pseudo", pseudo);
    sessionStorage.setItem("theme", theme);
    sessionStorage.setItem("nbQuestion", nbQuestion);
    sessionStorage.setItem("difficulte", difficulte);

    // Rediriger vers la nouvelle page
    window.location.href = "page/game.html";

    //TODO: suite de la logique pour la création et le hoste de la game

}

function join_game() {
    const pseudo = document.getElementById("name").value;
    const code = document.getElementById("code").value;

    
    sessionStorage.setItem("pseudo", pseudo);
    sessionStorage.setItem("code", code);
    //TODO: fonction pour rejoindre une partie
}