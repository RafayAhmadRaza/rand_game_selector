const form = document.getElementById('add-game-form');
const message = document.getElementById('message');
form.addEventListener('submit', function (event) {
    event.preventDefault();
    console.log("SUBMIT EVENT CAUGHT");
    console.log("Default prevented:", event.defaultPrevented);


    const formData = new FormData(form);
    const game = Object.fromEntries(formData.entries());

    console.log(game);

    fetch('http://127.0.0.1:8810/add_game', {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(game)
    })
        .then(response => {
            if (!response.ok) {
                throw new Error("Failed to add game: " + response.status);
            }

            return response.json();
        })
        .then(data => {
            message.textContent = "Game added successfully!";
            message.style.color = "green";
            form.reset();
            console.log(data);
        })
        .catch(error => {
            message.textContent = error.message;
            message.style.color = "red";
            console.error(error);
        });
})
