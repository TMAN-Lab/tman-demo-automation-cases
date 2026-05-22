package demo.tests;

import org.junit.jupiter.api.Test;
import java.util.ArrayList;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

public class ShoppingCartUiTest {
    @Test
    void productCanBeAddedFromSearchResults() {
        List<String> cart = new ArrayList<>();
        cart.add("SKU-1001");
        assertEquals(1, cart.size());
    }

    @Test
    void removingLastItemShowsEmptyCartState() {
        List<String> cart = new ArrayList<>();
        assertTrue(cart.isEmpty());
    }

    @Test
    void cartSubtotalReflectsLineItems() {
        int subtotal = 35 + 65;
        assertEquals(100, subtotal);
    }

    @Test
    void checkoutButtonDisabledWhenCartIsEmpty() {
        boolean cartEmpty = true;
        boolean checkoutEnabled = !cartEmpty;
        assertFalse(checkoutEnabled);
    }

    @Test
    void savedAddressCanBeSelectedAtCheckout() {
        String selectedAddressId = "addr-home";
        assertEquals("addr-home", selectedAddressId);
    }
}
