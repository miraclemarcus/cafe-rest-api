from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean
import random

'''
Docs published to

https://documenter.getpostman.com/view/51435259/2sBXVfkXuS
'''

app = Flask(__name__)

# CREATE DB
class Base(DeclarativeBase):
    pass
# Connect to Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafes.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)


# Cafe TABLE Configuration
class Cafe(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    map_url: Mapped[str] = mapped_column(String(500), nullable=False)
    img_url: Mapped[str] = mapped_column(String(500), nullable=False)
    location: Mapped[str] = mapped_column(String(250), nullable=False)
    seats: Mapped[str] = mapped_column(String(250), nullable=False)
    has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=False)
    can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=False)
    coffee_price: Mapped[str] = mapped_column(String(250), nullable=True)

    def to_dict(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")



# HTTP GET - Read Record
@app.route("/random", methods = ["GET"])
def get_random_cafe():
    result = db.session.execute(db.select(Cafe))
    all_cafes = result.scalars().all()
    random_cafe = random.choice(all_cafes)

    return jsonify(cafe=random_cafe.to_dict())

@app.route("/all", methods = ["GET"])
def get_all_cafes():
    result = db.session.execute(db.select(Cafe))
    all_cafes = result.scalars().all()

    return jsonify(cafes=[cafe.to_dict() for cafe in all_cafes])

@app.route("/search", methods = ["GET"])
def search():
    location = request.args.get("loc")
    if not location:
        return jsonify(error={
            "Ummm": "Enter a location."
        })

    result = db.session.execute(db.select(Cafe).where(Cafe.location.ilike(location)))
    selected_cafes = result.scalars().all()

    if len(selected_cafes) == 0:
        return jsonify(error={
            "Not Found": "Sorry, we don't have a coffee at that location."
        })

    return jsonify(cafes=[cafe.to_dict() for cafe in selected_cafes])


# HTTP POST - Create Record

@app.route("/add", methods=["POST"])
def add():
    new_cafe = Cafe(
        name=request.form.get("name"),
        map_url=request.form.get("map_url"),
        img_url=request.form.get("img_url"),
        location=request.form.get("loc"),
        has_sockets=bool(request.form.get("has_sockets")),
        has_toilet=bool(request.form.get("has_toilet")),
        has_wifi=bool(request.form.get("has_wifi")),
        can_take_calls=bool(request.form.get("can_take_calls")),
        seats=request.form.get("seats"),
        coffee_price=request.form.get("coffee_price"),
    )
    db.session.add(new_cafe)
    db.session.commit()
    return jsonify(response={"success": "Successfully added the new cafe."})

# HTTP PUT/PATCH - Update Record

@app.route("/update_price/<int:cafe_id>", methods=["PATCH"])
def update_price(cafe_id):
    try:
        cafe = Cafe.query.get(cafe_id)

        if cafe is None:
            raise AttributeError

        new_price = request.args.get("new_price")

        if not new_price:
            return jsonify(error="Missing new_price parameter."), 400

        cafe.coffee_price = new_price
        db.session.commit()

        return jsonify(response={"success": f"Successfully updated price for cafe {cafe_id}."})
    except AttributeError:
        return jsonify(error="Cafe not found."), 404
    # except ValueError:
    #     return jsonify(error="Invalid price format."), 400


# HTTP DELETE - Delete Record

@app.route("/report-closed/<int:cafe_id>", methods=["DELETE"])
def delete(cafe_id):

    api_key = request.args.get('api_key')

    if api_key != "TopSecretAPIKey":
        return jsonify(error="Sorry, that is not allowed. Make sure you have the correct api_key."), 403

    # Find the cafe
    cafe_to_delete = Cafe.query.get(cafe_id)

    if cafe_to_delete is None:
        return jsonify(error={"Not Found": "Sorry, a cafe with that id was not found in the database."}), 404

    # Delete the cafe
    db.session.delete(cafe_to_delete)
    db.session.commit()

    return jsonify(response={"success": "Successfully deleted the cafe from the database."})

if __name__ == '__main__':
    app.run(debug=True)
