Post :Invoke-RestMethod -Uri http://127.0.0.1:5000/videojuegos -Method Post -Body '{"titulo":"Poppy Playtime", "plataforma":"PC", "precio":20.0}' -ContentType "application/json" 
Get List: Invoke-RestMethod -Uri http://127.0.0.1:5000/videojuegos -Method Get
Put: Invoke-RestMethod -Uri http://127.0.0.1:5000/videojuegos/1 -Method Put -Body '{"precio":39.99}' -ContentType "application/json"
Get : Invoke-RestMethod -Uri http://127.0.0.1:5000/videojuegos -Method Get
Delete: Invoke-RestMethod -Uri http://127.0.0.1:5000/videojuegos/1 -Method Delete