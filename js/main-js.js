document.addEventListener('DOMContentLoaded', function() {
    const joinButton = document.getElementById("btn-join");
    const hostButton = document.getElementById("btn-host");
    const backButtonJoin = document.getElementById("btn-back-join");
    const backButtonHost = document.getElementById("btn-back-host");
    const lunchContainer = document.getElementById("lunch-Form");

    joinButton.addEventListener('click', function(event) {
        event.preventDefault();
        const elementToChange = document.getElementById("join-form");
        if (elementToChange) {
            lunchContainer.classList.remove("transition");
            lunchContainer.classList.add("transition-hidden");
            setTimeout(function() {
                lunchContainer.classList.add("display-none");
                elementToChange.classList.remove("display-none");
                setTimeout(function() {
                    elementToChange.classList.remove("transition-hidden");
                    elementToChange.classList.add("transition");
                }, 10);
            }, 300);
        } else {
            console.log("Element not found");
        }
        console.log("Bouton join cliqué");
    });

    hostButton.addEventListener('click', function(event) {
        event.preventDefault();
        const elementToChange = document.getElementById("host-form");
        if (elementToChange) {
            lunchContainer.classList.remove("transition");
            lunchContainer.classList.add("transition-hidden");
            setTimeout(function() {
                lunchContainer.classList.add("display-none");
                elementToChange.classList.remove("display-none");
                setTimeout(function() {
                    elementToChange.classList.remove("transition-hidden");
                    elementToChange.classList.add("transition");
                }, 10);
            }, 300);
        } else {
            console.log("Element not found");
        }
        console.log("Bouton host cliqué");
    });

    backButtonJoin.addEventListener('click', function(event) {
        event.preventDefault();
        const elementToChange = document.getElementById("join-form");
        if (elementToChange) {
            elementToChange.classList.remove("transition");
            elementToChange.classList.add("transition-hidden");
            setTimeout(function() {
                elementToChange.classList.add("display-none");
                lunchContainer.classList.remove("display-none");
                setTimeout(function() {
                    lunchContainer.classList.remove("transition-hidden");
                    lunchContainer.classList.add("transition");
                }, 10);
            }, 300);
        } else {
            console.log("Element not found");
        }
        console.log("Bouton back join cliqué");
    });

    backButtonHost.addEventListener('click', function(event) {
        event.preventDefault();
        const elementToChange = document.getElementById("host-form");
        if (elementToChange) {
            elementToChange.classList.remove("transition");
            elementToChange.classList.add("transition-hidden");
            setTimeout(function() {
                elementToChange.classList.add("display-none");
                lunchContainer.classList.remove("display-none");
                setTimeout(function() {
                    lunchContainer.classList.remove("transition-hidden");
                    lunchContainer.classList.add("transition");
                }, 10);
            }, 300);
        } else {
            console.log("Element not found");
        }
        console.log("Bouton back host cliqué");
    });
});

function create_game() {
    event.preventDefault();
    const pseudo = document.getElementById("name").value;
    const theme = document.getElementById("theme").value;
    const nbQuestion = document.getElementById("nb_question").value;
    const difficulte = document.getElementById("difficulte").value;
    console.log("Pseudo:", pseudo);
    console.log("Thème:", theme);
    console.log("Nombre de questions:", nbQuestion);
    console.log("Difficulté:", difficulte);
    sessionStorage.setItem("pseudo", pseudo);
    sessionStorage.setItem("theme", theme);
    sessionStorage.setItem("nbQuestion", nbQuestion);
    sessionStorage.setItem("difficulte", difficulte);
    window.location.href = "page/game.html";
}

function join_game() {
    const pseudo = document.getElementById("name").value;
    const code = document.getElementById("code").value;
    sessionStorage.setItem("pseudo", pseudo);
    sessionStorage.setItem("code", code);
}