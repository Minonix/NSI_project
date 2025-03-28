document.addEventListener('DOMContentLoaded', function() {
    const joinButton = document.getElementById("btn-join");
    const hostButton = document.getElementById("btn-host");
    const backButtonJoin = document.getElementById("btn-back-join");
    const backButtonHost = document.getElementById("btn-back-host");
    const lunchContainer = document.getElementById("lunch-Form");


    try {
        fetch('http://127.0.0.1:5000/quit', { method: 'GET' });
    } catch (error) {
        console.log("erreur : ", error);
    }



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

function create_game(event) {
    event.preventDefault();
    const pseudo = document.getElementById("username").value;
    const theme = document.getElementById("theme").value;
    const nbQuestion = parseInt(document.getElementById("number").value, 10); // Conversion en entier
    const difficulte = document.getElementById("difficulty").value;

    if (difficulte  == 'Facile') {
        const difficulty = 1;
    } else if (difficulte == 'Moyen') {
        const difficulty = 2;
    } else if (difficulte == 'Difficile') {
        const difficulty = 3;
    } else {
        const difficulty = 4;
    }


    sessionStorage.setItem("pseudo", pseudo);
    sessionStorage.setItem("theme", theme);
    sessionStorage.setItem("nbQuestion", nbQuestion);
    sessionStorage.setItem("difficulte", difficulty);

    fetch('http://127.0.0.1:5000/host', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            username: pseudo,
            theme: theme,
            number: nbQuestion,
            difficulty: difficulty
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data);
        sessionStorage.setItem("code", data.code);
        window.location.href = "page/game.html";
    })
    .catch(error => console.error('Error:', error));

}

function join_game(event) {
    event.preventDefault();
    const pseudo = document.getElementById("name").value;
    const code = document.getElementById("code").value;
    sessionStorage.setItem("pseudo", pseudo);
    sessionStorage.setItem("code", code);

    fetch('http://127.0.0.1:5000/join', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            username: pseudo,
            code: code
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data);
        if (data.status == "Client Started") {
            window.location.href = "page/game.html";
        } else {
            alert("Code invalide");
        }
    })
    .catch(error => console.error('Error:', error));

    
}