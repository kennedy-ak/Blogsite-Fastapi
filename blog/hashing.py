from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class Hash():
    @staticmethod
    def bcrypt(password: str) -> str:
        """
        Hash a password using bcrypt
        Args:
            password (str): The plain text password
        Returns:
            str: Hashed password
        """
        return pwd_context.hash(password)
    

    def verify(plain_password, hashed_password):
        return pwd_context.verify(plain_password, hashed_password)
