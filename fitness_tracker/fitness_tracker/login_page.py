"""Frontend for the Login page. Backend logic lives in login_state.py."""

import reflex as rx

from .login_state import LoginState


def login() -> rx.Component:
    return rx.center(
        rx.vstack(
            rx.heading("Login", size="7", color_scheme="violet"),
            # rx.cond only renders its second argument while the condition is true -
            # so this error box is invisible until a login attempt fails.
            rx.cond(
                LoginState.error != "",
                rx.callout(
                    LoginState.error,
                    color_scheme="red",
                    width="100%",
                ),
            ),

            # These are Reflex frontend component. they call backend methdos when anything chnages. for example when user types in email field,
            # it calls set_login_email method from login_state.py and updates the value of login_email variable in backend.
            rx.input(
                placeholder="Email",
                type="email",
                value=LoginState.login_email,
                on_change=LoginState.set_login_email,  # runs on every keystroke
                width="100%",
                size="3",
            ),

            # These are Reflex frontend component. they call backend methdos when anything chnages. for example when user types in password field,
            # it calls set_login_password method from login_state.py and updates the value of login_password variable in backend.
            rx.input(
                placeholder="Password",
                type="password",  # masks the characters as dots
                value=LoginState.login_password,
                on_change=LoginState.set_login_password,
                width="100%",
                size="3",
            ),

            # These are Reflex frontend component. they call backend methdos when anything chnages. for example when user clicks on login button,
            # it calls handle_login method from login_state.py and checks if the email and password are correct. if they are correct, it redirects to home page otherwise it shows error message. 
            rx.button(
                "Login",
                on_click=LoginState.handle_login,
                width="100%",
                size="3",
                color_scheme="violet",
            ),
            # Here we show a link to the Register page for users who don't have an account yet. It's a horizontal stack of text and a link.
            rx.hstack(
                rx.text("Don't have an account?", color="gray"),
                rx.link("Sign Up", href="/register", color_scheme="violet", weight="bold"),
                spacing="2",
            ),
            spacing="4",
            width="24em",
            padding="2em",
            background="var(--color-panel-solid)",  
            border="1px solid var(--gray-6)",
            border_radius="var(--radius-4)",
        ),
        height="100vh",
        background="linear-gradient(135deg, var(--blue-3), var(--purple-3))",
    )
