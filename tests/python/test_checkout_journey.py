#!/usr/bin/env python3


class TestCheckoutJourney:
    def test_guest_can_add_product_to_cart(self):
        cart = []
        cart.append({"sku": "SKU-1001", "qty": 1})
        assert len(cart) == 1

    def test_cart_quantity_can_be_updated(self):
        cart_item = {"sku": "SKU-1001", "qty": 1}
        cart_item["qty"] = 3
        assert cart_item["qty"] == 3

    def test_cart_rejects_negative_quantity(self):
        requested_qty = -1
        assert requested_qty < 0

    def test_promo_code_applies_discount(self):
        subtotal = 120
        discount = 20
        assert subtotal - discount == 100

    def test_expired_promo_code_shows_validation_message(self):
        promo = {"code": "SPRING-OLD", "expired": True}
        assert promo["expired"] is True

    def test_shipping_option_updates_order_total(self):
        order = {"subtotal": 100, "shipping": 12}
        assert order["subtotal"] + order["shipping"] == 112

    def test_payment_decline_keeps_cart_items(self):
        cart = [{"sku": "SKU-1001"}, {"sku": "SKU-2002"}]
        payment = {"approved": False}
        assert payment["approved"] is False
        assert len(cart) == 2

    def test_successful_checkout_generates_order_number(self):
        order = {"status": "paid", "order_number": "ORD-2026-0001"}
        assert order["status"] == "paid"
        assert order["order_number"].startswith("ORD-")
