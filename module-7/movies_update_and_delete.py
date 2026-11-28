# Mollee Beck
# November 28, 2026
# Assignment: Movies - Update & Deletes
# Purpose: Insert, update, and delete records in the movies database.

import mysql.connector
from mysql.connector import errorcode
from dotenv import dotenv_values


# Database configuration
secrets = dotenv_values("../module-5/.env")

config = {
    "user": secrets["USER"],
    "password": secrets["PASSWORD"],
    "host": secrets["HOST"],
    "database": secrets["DATABASE"],
    "raise_on_warnings": True
}


# Function to display films
def show_films(cursor, title):

    # Execute an INNER JOIN query on all tables
    cursor.execute(
        "SELECT film_name AS Name, film_director AS Director, "
        "genre_name AS Genre, studio_name AS 'Studio Name' "
        "FROM film "
        "INNER JOIN genre ON film.genre_id = genre.genre_id "
        "INNER JOIN studio ON film.studio_id = studio.studio_id"
    )

    # Get the results from the cursor object
    films = cursor.fetchall()

    # Display the results
    print("\n-- {} --".format(title))

    for film in films:
        print(
            "Film Name: {}\nDirector: {}\nGenre Name: {}\nStudio Name: {}\n"
            .format(film[0], film[1], film[2], film[3])
        )

        # Connect to the movies database
try:
    db = mysql.connector.connect(**config)

    cursor = db.cursor()

    # Display the original films
    show_films(cursor, "DISPLAYING FILMS")

    # Insert a new film
    cursor.execute(
        "INSERT INTO film "
        "(film_name, film_releaseDate, film_runtime, "
        "film_director, studio_id, genre_id) "
        "VALUES ('Jaws', '1975', 124, "
        "'Steven Spielberg', 3, 1)"
    )

    db.commit()

    # Display films after insert
    show_films(cursor, "DISPLAYING FILMS AFTER INSERT")

    # Update Alien's genre to Horror
    cursor.execute(
        "UPDATE film SET genre_id = 1 "
        "WHERE film_name = 'Alien'"
    )

    db.commit()

    # Display films after update
    show_films(cursor, "DISPLAYING FILMS AFTER UPDATE")

except mysql.connector.Error as err:
    if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        print("Invalid username or password.")
    elif err.errno == errorcode.ER_BAD_DB_ERROR:
        print("The database does not exist.")
    else:
        print(err)

finally:
    if 'db' in locals() and db.is_connected():
        db.close()
        print("\nMySQL connection closed.")