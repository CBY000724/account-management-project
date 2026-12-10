from django.shortcuts import render,redirect
from django.db import connection

def _fetch_all(sql, params=None):
    with connection.cursor() as cursor:
        cursor.execute(sql, params or [])
        columns = [col[0] for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

def _fetch_one(sql, params=None):
    rows = _fetch_all(sql, params)
    return rows[0] if rows else None


def account_list(request):
    accounts = _fetch_all(
        "SELECT id, service_name, username, email, memo, created_at, updated_at "
        "FROM accounts ORDER BY id DESC"
    )
    return render(request, "account/list.html", {"accounts": accounts})

def insert_form(request):
    return render(request, "account/insert.html")

def insert(request):
    if request.method == "POST":
        service_name = request.POST.get("service_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        memo = request.POST.get("memo")

        sql = """
            INSERT INTO accounts
            (service_name,username,email,memo)
            VALUES (%s, %s, %s, %s)
        """
        with connection.cursor() as cursor:
            cursor.execute(sql,[service_name,username,email,memo])

    return redirect("account:account_list")

def detail(request, account_id):
    account = _fetch_one(
        "SELECT id, service_name, username, email, memo, created_at, updated_at "
        "FROM accounts WHERE id = %s",
        [account_id],
    )
    if account is None:
        return redirect("account:account_list")
    return render(request, "account/detail.html", {"account": account})

def edit_form(request, account_id):
    account = _fetch_one(
        "SELECT id, service_name, username, email, memo "
        "FROM accounts WHERE id = %s",
        [account_id],
    )
    if account is None:
        return redirect("account:account_list")
    return render(request, "account/edit.html", {"account": account})

def update(request, account_id):
    if request.method == "POST":
        service_name = request.POST.get("service_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        memo = request.POST.get("memo")

        sql = """
            UPDATE accounts
            SET service_name=%s, username=%s, email=%s, memo=%s
            WHERE id=%s
        """
        with connection.cursor() as cursor:
            cursor.execute(sql, [service_name, username, email, memo, account_id])

    return redirect("account:account_list")

def delete(request, account_id):
    if request.method == "POST":
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM accounts WHERE id = %s", [account_id])

    return redirect("account:account_list")