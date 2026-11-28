from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Catalogo Film API")


class Film(BaseModel):
    id: int
    titolo: str
    regista: str
    anno_uscita: int
    genere: str

film_db: dict[int, dict] = {
    1: {"id": 1,"titolo": "Spirited Away","regista": "Hayao Miyazaki","anno_uscita": 2001,"genere": "Animazione / Fantasy"},
    2: {"id": 2,"titolo": "Inception","regista": "Christopher Nolan","anno_uscita": 2010,"genere": "Fantascienza / Thriller"},
    3: {"id": 3, "titolo": "Whiplash","regista": "Damien Chazelle","anno_uscita": 2014,"genere": "Drammatico / Musica"}
}

@app.get("/film", response_model=list[Film])
def get_film():
    return list(film_db.values())

@app.get("/film/{film_id}", response_model=Film)
def get_filmid(film_id: int):
    film = film_db.get(film_id)
    if film is None:
        raise HTTPException(status_code=404, detail="Film con ID "+film_id+" non trovato")
    return film
