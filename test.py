import requests
import hello

a = requests.get(
    "https://data.geo.admin.ch/api/stac/v1/collections/ch.bfs.historisierte-administrative_grenzen_k4/items/historisierte-administrative_grenzen_k4"
)

hello.main()
