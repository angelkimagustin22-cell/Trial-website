from flask import Blueprint


about_page = Blueprint("about_page", __name__)


@about_page.route("/about")
def about():
	return "This is the about page."
