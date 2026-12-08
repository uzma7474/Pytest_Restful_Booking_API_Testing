from config.config import Config



#===============================================================================================================================

def valid_credentials():
    """
    Returns valid authentication credentials.
    """

    return {"username": Config.get_username(), "password": Config.get_password()}

#===============================================================================================================================

def invalid_username_credentials():
    """
    Invalid username with valid password.
    """

    return {"username": "invalid_user", "password": Config.get_password()}


#===============================================================================================================================

def invalid_password_credentials():
    """
    Valid username with invalid password.
    """

    return {"username": Config.get_username(), "password": "invalid_password"}


#===============================================================================================================================

def invalid_credentials():
    """
    Invalid username and password.
    """

    return {"username": "invalid_user", "password": "invalid_password"}

#===============================================================================================================================


def empty_username():
    """
    Empty username.
    """

    return {"username": "", "password": Config.get_password()}


#===============================================================================================================================


def empty_password():
    """
    Empty password.
    """

    return {"username": Config.get_username(), "password": ""}


#===============================================================================================================================


def empty_credentials():
    """
    Empty username and password.
    """

    return {"username": "", "password": ""}

#===============================================================================================================================