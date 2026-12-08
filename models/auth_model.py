from pydantic import BaseModel, ConfigDict, Field


#===============================================================================================================================

class AuthRequest(BaseModel):
    """
    Request model for POST /auth.
    """

    model_config = ConfigDict(extra="forbid")

    username: str = Field(..., min_length=1)

    password: str = Field(..., min_length=1)



#===============================================================================================================================

class AuthResponse(BaseModel):
    """
    Response model for POST /auth.
    """

    model_config = ConfigDict(extra="forbid")

    token: str = Field(..., min_length=1)
