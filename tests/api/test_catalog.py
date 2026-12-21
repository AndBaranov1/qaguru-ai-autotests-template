from decimal import Decimal

import allure
import pytest

from tests.support.asserts import assert_status, assert_validation_error

pytestmark = [allure.epic("BookShelf API"), allure.feature("Каталог")]


@allure.title("Каталог: limit за границей 1..100 - ошибка 422 по полю limit")
@pytest.mark.req("BS-8")
@pytest.mark.parametrize("limit", [0, 101])
def test_limit_outside_range_rejected(api, limit):
    response = api.list_books(limit=limit)

    assert_validation_error(response, "limit")


@allure.title("Каталог: цена ровно на границах фильтра - книги в выдаче")
@pytest.mark.req("BS-9")
def test_price_filter_bounds_inclusive(api, books):
    token = books.payload()["title"]
    for price in (100, 200, 300):
        books.book(title=f"{token} {price}", price=price)

    response = api.list_books(search=token, min_price=100, max_price=200, limit=100)

    assert_status(response, 200)
    prices = sorted(Decimal(str(item["price"])) for item in response.json()["items"])
    assert prices == [Decimal("100"), Decimal("200")]


@allure.title("Каталог: in_stock=true, свои книги с остатком 0 и 1 - в выдаче только книга с остатком 1")
@pytest.mark.req("BS-10")
def test_in_stock_filter_keeps_only_positive_stock(api, books):
    token = books.payload()["title"]
    out_of_stock = books.book(title=f"{token} stock0", stock=0)
    in_stock = books.book(title=f"{token} stock1", stock=1)

    response = api.list_books(search=token, in_stock="true", limit=100)

    assert_status(response, 200)
    ids = {item["id"] for item in response.json()["items"]}
    assert ids == {in_stock["id"]}, (
        f"Ожидали только книгу {in_stock['id']} (остаток 1), без {out_of_stock['id']} (остаток 0); "
        f"получили {sorted(ids)}")


@allure.title("Каталог: in_stock=true, все свои книги с остатком 0 - пустая выдача")
@pytest.mark.req("BS-10")
def test_in_stock_filter_returns_empty_for_zero_stock(api, books):
    token = books.payload()["title"]
    created = {books.book(title=f"{token} stock0-{n}", stock=0)["id"] for n in (1, 2)}
    unfiltered = api.list_books(search=token, limit=100)
    assert_status(unfiltered, 200)
    assert {item["id"] for item in unfiltered.json()["items"]} == created, (
        "Предусловие: поиск по метке без фильтра должен находить обе созданные книги")

    response = api.list_books(search=token, in_stock="true", limit=100)

    assert_status(response, 200)
    assert response.json()["items"] == []


@allure.title("Каталог: in_stock=true, свои книги с остатком 1, 2 и 10 - в выдаче ровно эти три книги")
@pytest.mark.req("BS-10")
def test_in_stock_filter_returns_all_positive_stock(api, books):
    token = books.payload()["title"]
    created = {books.book(title=f"{token} stock{stock}", stock=stock)["id"] for stock in (1, 2, 10)}

    response = api.list_books(search=token, in_stock="true", limit=100)

    assert_status(response, 200)
    items = response.json()["items"]
    assert len(items) == 3
    assert {item["id"] for item in items} == created


@allure.title("Каталог: фильтр цены 100..200 и in_stock=true - в выдаче только книга в диапазоне с остатком")
@pytest.mark.req("BS-9", "BS-10")
def test_price_and_in_stock_filters_combined(api, books):
    token = books.payload()["title"]
    match = books.book(title=f"{token} in-range stock1", price=150, stock=1)
    rejected = {
        books.book(title=f"{token} in-range stock0", price=150, stock=0)["id"],
        books.book(title=f"{token} out-of-range stock1", price=300, stock=1)["id"],
        books.book(title=f"{token} out-of-range stock0", price=300, stock=0)["id"],
    }

    response = api.list_books(search=token, min_price=100, max_price=200, in_stock="true", limit=100)

    assert_status(response, 200)
    ids = {item["id"] for item in response.json()["items"]}
    assert ids == {match["id"]}, (
        f"Ожидали только книгу {match['id']} (цена 150, остаток 1), без {sorted(rejected)}; "
        f"получили {sorted(ids)}")
