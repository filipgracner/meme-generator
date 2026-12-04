# Meme Generator

Meme Generator je preprosta aplikacija, ki uporabniku omogoča vnos poljubne fotografije, zgornjega in ali spodnjega napisa, iz katerih aplikacija ustvari meme - besedilo napiše na sliko.

Aplikacija je napisana v Pythonu. Uporablja ogrodje Flask in knjižnico Pillow ter Docker za zagon.

## Funkcionalnosti

- Nalaganje slike prek spletnega obrazca
- Vnos zgornjega in spodnjega besedila
- Poravnava in zapis besedila na sredino slike
- Prikaz meme-a v brskalniku

## Uporaba generatorja

1. Izberite sliko za predlogo meme-a.
2. Vnesite zgornji in spodnji napis (ali vsaj enega od njiju).
3. Kliknite na gumb "Ustvari meme".
4. Uživajte v ustvarjenem meme-u (meme se nahaja tudi v mapi "static/" znotraj containerja).
5. Če želite ustvariti novega, pritisnite na povezavo do začetne strani ("Na začetno stran").

## Zagon z Dockerjem

Za zagon potrebujete nameščen Docker.

V korenski mapi projekta zgradite Docker sliko (Docker image):

```bash
docker build -t meme-generator .
```

Zaženite Docker container:

```bash
docker run --name meme-generator -p 5000:5000 meme-generator
```

Aplikacija je zdaj dostopna na:

```text
http://localhost:5000
```

Če se container ustavi in ga želite znova zagnati, zaženite ukaz:

```bash
docker start meme-generator
```

V primeru dvomov, ali generator deluje, preverite, ali je container aktiven:

```bash
docker ps
```