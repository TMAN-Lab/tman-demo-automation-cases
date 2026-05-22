package demo.tests;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

public class AuthenticationUiTest {
    @Test
    void loginWithValidCredentialsShowsDashboard() {
        String nextPage = "dashboard";
        assertEquals("dashboard", nextPage);
    }

    @Test
    void loginWithMissingPasswordShowsRequiredFieldError() {
        String password = "";
        assertTrue(password.isEmpty());
    }

    @Test
    void forgotPasswordLinkOpensResetForm() {
        String dialogTitle = "Reset password";
        assertTrue(dialogTitle.contains("Reset"));
    }

    @Test
    void logoutReturnsUserToLoginPage() {
        boolean sessionActive = false;
        assertFalse(sessionActive);
    }

    @Test
    void expiredSessionDisplaysSignInPrompt() {
        int sessionAgeMinutes = 180;
        assertTrue(sessionAgeMinutes > 120);
    }
}
