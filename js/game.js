document.addEventListener('DOMContentLoaded', function () {
    const reponseButton = document.querySelector('.btn_reponse');
    const code = sessionStorage.getItem('code');
    const boxCode = document.getElementById('box-code');

    const compteurButton = document.getElementById('compteur');
    let compteur = 1;

    compteurButton.textContent = compteur;

    if (code) {
        console.log("le code : ", code);
        boxCode.textContent = code;
    }

    if (reponseButton) {
        reponseButton.addEventListener('click', function (event) {
            event.preventDefault(); // Empêcher le comportement par défaut du bouton

            const button = this;
            const icon = button.querySelector('.icon');

            compteur += 1;
            compteurButton.textContent = compteur;
            console.log(compteur);

            // Ajouter la classe pour l'animation
            button.classList.add('animate');

            // Supprimer la classe après l'animation pour pouvoir la rejouer
            setTimeout(() => {
                button.classList.remove('animate');
            }, 1000); // Durée de l'animation
        });
    };

    //TODO: ne fonctionne pas, jsp pk
    const buttonSkip = document.getElementById('skip');
    if (buttonSkip) {
        buttonSkip.addEventListener('click', function (event) {
            event.preventDefault(); // Empêcher le comportement par défaut du bouton
            compteur += 1;
            compteurButton.textContent = compteur;
            console.log(compteur);
        });
    }

});




