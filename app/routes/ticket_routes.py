import jdatetime
from flask import Blueprint, jsonify, render_template, redirect, url_for
from app.services.ticket_service import TicketService
from app.models.ticket import Ticket
from app.database import db


ticket_bp = Blueprint("tickets", __name__)


@ticket_bp.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@ticket_bp.route("/tickets", methods=["POST"])
def create_ticket():
    ticket = TicketService.generate_ticket()
    return redirect(url_for("tickets.receipt", ticket_id=ticket.id))


@ticket_bp.route("/receipt/<int:ticket_id>")
def receipt(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)
    jalali_datetime = jdatetime.datetime.fromgregorian(datetime=ticket.created_at)

    return render_template(
        "receipt.html",
        ticket=ticket,
        jalali_datetime=jalali_datetime
        )


@ticket_bp.route("/scan", methods=["GET"])
def scan_and_generate():
    ticket = TicketService.generate_ticket()
    return redirect(url_for("tickets.receipt", ticket_id=ticket.id))