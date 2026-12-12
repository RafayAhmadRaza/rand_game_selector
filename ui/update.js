const message = document.getElementById('message')
const game = document.getElementById('game')
const gamestatus = document.getElementById('status')
const btn = document.getElementById('submit')
function loadGames() {


    fetch(`http://127.0.0.1:8810/list_all_games`)
        .then(response => response.json())
        .then(data => {
            for (const item of data) {
                const option = document.createElement('option');
                const name = item.name
                option.textContent = item.name
                option.value = item.name;
                game.append(option)
            }
        });

}


function update_status() {

    const params = new URLSearchParams({
        name: game.value,
        status: gamestatus.value
    })

    fetch(`http://127.0.0.1:8810/update_status?${params}`, {
        method: "POST"
    }).then(
        response => {
            if (!response.ok) {
                throw new Error("Failed to update status: " + response.status);
            }

            return response.json();
        }
    ).then(data => {
        message.textContent = "Game status updated successfully!";
        message.style.color = "green";
        console.log(data);
    })
        .catch(error => {
            message.textContent = error.message;
            message.style.color = "red";
            console.error(error);
        });



}

loadGames();

btn.onclick = update_status;