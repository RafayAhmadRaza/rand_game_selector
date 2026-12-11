fetch("http://127.0.0.1:8810/list_all_games")
.then(response=> response.json())
.then(data=>{
    console.log(data);
});