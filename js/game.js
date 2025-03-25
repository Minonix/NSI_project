document.addEventListener('DOMContentLoaded', function () {
    const reponseButton = document.querySelector('.btn_reponse');
    const leaveButton = document.querySelector('.btn_quit');
    const boxCode = document.getElementById('box-code');
    const boxTheme = document.getElementById('box-theme');
    
    const code = sessionStorage.getItem('code');
    const theme = sessionStorage.getItem('theme');

    const compteurButton = document.getElementById('compteur');
    let compteur = 1;

    compteurButton.textContent = compteur;


    if (theme) {
        console.log("le theme : ", theme);
        boxTheme.textContent = theme;
    }

    if (code) {
        console.log("le code : ", code);
        boxCode.textContent = code;
    }

    if (reponseButton) {
        reponseButton.addEventListener('click', function (event) {
            event.preventDefault(); // Empêcher le comportement par défaut du bouton

            const button = this;
            const icon = button.querySelector('.icon');

            const reponse = document.getElementById('reponse').value;
            console.log(reponse);
            

            compteur += 1;
            compteurButton.textContent = compteur;
            nextQuestion(compteur);
            console.log(compteur);

            // Ajouter la classe pour l'animation
            button.classList.add('animate');

            // Supprimer la classe après l'animation pour pouvoir la rejouer
            setTimeout(() => {
                button.classList.remove('animate');
            }, 1000); // Durée de l'animation
        });
    };

    const buttonSkip = document.querySelector('.btn-skip');
    if (buttonSkip) {
        buttonSkip.addEventListener('click', function (event) {
            event.preventDefault(); // Empêcher le comportement par défaut du bouton
            compteur += 1;
            compteurButton.textContent = compteur;
            nextQuestion(compteur);
            console.log(compteur);
        });
    }

});




function nextQuestion(compteur) {
    //TODO: fetch sur la fonction pour obtenir la prochaine question

    const nbQuestion = sessionStorage.getItem('nbQuestion');
    if (compteur > nbQuestion) {
        window.location.href = "score.html";
    }
}