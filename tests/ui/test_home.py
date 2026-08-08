from pages.home_page import HomePage


def test_logout(logged_user):
    home = HomePage(logged_user)

    home.open()
    home.logout()

    assert home.is_logged_in() is False


def test_search_existing_product(logged_user):
    home = HomePage(logged_user)

    home.open()

    assert home.search_product("Hammer") is True


def test_search_non_existing_product(logged_user):
    home = HomePage(logged_user)

    home.open()

    assert home.search_product("Bad product") is False


def test_get_products_name(logged_user):
    home = HomePage(logged_user)

    home.open()

    home.search_product("Hammer")
    home.is_searched()

    names = home.get_product_names()

    assert len(names) > 0

    for name in names:
        assert "Hammer" in name


def test_select_category(logged_user):
    home = HomePage(logged_user)

    home.open()

    home.select_category("Pliers")

    names = home.get_product_names()

    assert len(names) > 0
    assert "Pliers" in names


def test_product_count(logged_user):
    home = HomePage(logged_user)

    home.open()

    assert home.search_product("rththth") is False

    logged_user.wait_for_load_state("networkidle")

    assert home.get_products_count() == 0



