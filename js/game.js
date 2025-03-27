document.addEventListener('DOMContentLoaded', function () {
    const reponseButton = document.querySelector('.btn_reponse');
    const skipButton = document.querySelector('.btn-skip');
    const leaveButton = document.querySelector('.btn_quit');
    const boxCode = document.getElementById('box-code');
    const boxTheme = document.getElementById('box-theme');
    const compteurButton = document.getElementById('compteur');
    const questionElement = document.querySelector('.question');
    const loadingSpinner = document.getElementById('loading-spinner'); // Récupérer la roue de chargement
    const nbQuestion = parseInt(sessionStorage.getItem('nbQuestion'), 10);
    let compteur = 1;

    const code = sessionStorage.getItem('code');
    const theme = sessionStorage.getItem('theme');

    if (theme) boxTheme.textContent = theme;
    if (code) boxCode.textContent = code;

    // Fonction pour afficher la roue de chargement
    function showLoadingSpinner() {
        loadingSpinner.style.display = 'flex';
    }

    // Fonction pour masquer la roue de chargement
    function hideLoadingSpinner() {
        loadingSpinner.style.display = 'none';
    }

    // Fonction pour désactiver les boutons
    function disableButtons() {
        if (reponseButton) reponseButton.disabled = true;
        if (skipButton) skipButton.disabled = true;
    }

    // Fonction pour activer les boutons
    function enableButtons() {
        if (reponseButton) reponseButton.disabled = false;
        if (skipButton) skipButton.disabled = false;
    }

    // Fonction pour charger une question
    async function fetchQuestion() {
        showLoadingSpinner(); // Afficher la roue de chargement pendant la récupération
        try {
            const response = await fetch('http://127.0.0.1:5000/waitForMessage', { method: 'GET' });
            const data = await response.json();
            return data.message;
        } catch (error) {
            console.error('Erreur lors de la récupération de la question :', error);
            return "Erreur lors du chargement de la question.";
        } finally {
            hideLoadingSpinner(); // Masquer la roue de chargement une fois la récupération terminée
        }
    }

    // Fonction pour afficher la question actuelle
    function displayQuestion(question) {
        questionElement.textContent = question;
    }

    // Fonction pour gérer la logique de la prochaine question
    async function nextQuestion() {
        if (compteur > nbQuestion) {
            window.location.href = "score.html"; // Redirection vers la page des scores
            return;
        }

        // Désactiver les boutons pendant le chargement
        disableButtons();

        // Charger et afficher la question
        const question = await fetchQuestion();
        displayQuestion(question);

        // Activer les boutons une fois la question affichée
        enableButtons();

        // Mettre à jour le compteur
        compteurButton.textContent = `${compteur} / ${nbQuestion}`;
    }

    // Initialisation : charger la première question
    async function initGame() {
        showLoadingSpinner(); // Afficher la roue de chargement au début

        const firstQuestion = await fetchQuestion();
        displayQuestion(firstQuestion); // Afficher immédiatement la première question

        compteurButton.textContent = `${compteur} / ${nbQuestion}`;
        
        hideLoadingSpinner(); // Masquer la roue de chargement une fois la première question chargée
    }

    // Gestion du bouton "Répondre"
    if (reponseButton) {
        reponseButton.addEventListener('click', async function (event) {
            event.preventDefault();

            const msg = document.getElementById('reponse').value;
            console.log("Réponse envoyée :", msg);

            const button = this;

            // Ajouter la classe pour l'animation
            button.classList.add('animate');

            // Supprimer la classe après l'animation pour pouvoir la rejouer
            setTimeout(() => {
                button.classList.remove('animate');
            }, 1000); // Durée de l'animation

            fetch(`http://127.0.0.1:5000/sendmessage?msg=${encodeURIComponent(msg)}`, {
                method: 'GET',
            })
                .then(response => response.json())
                .then(data => {
                    if (data.status) {
                        console.log('Réponse envoyée avec succès :', msg);
                    } else {
                        console.error('Échec de l\'envoi de la réponse :', msg);
                    }
                })
                .catch(error => {
                    console.error('Erreur lors de l\'envoi de la réponse :', error);
                });

            compteur += 1;
            await nextQuestion(); // Afficher la prochaine question
        });
    }

    // Gestion du bouton "Skip"
    if (skipButton) {
        skipButton.addEventListener('click', async function (event) {
            event.preventDefault();
            compteur += 1;
            await nextQuestion(); // Afficher la prochaine question
        });
    }

    // Initialiser le jeu
    initGame();
});