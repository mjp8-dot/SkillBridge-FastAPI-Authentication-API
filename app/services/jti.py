from sqlalchemy.ext.asyncio import AsyncSession
from app.models.database import BlackList
from rich import print

async def add_jti(jti : str, session : AsyncSession):

    blacklisted_token = BlackList(jti=jti)

    session.add(blacklisted_token)

    await session.commit()

    print(f"[bold red]Token with jti {jti} has been blacklisted.[/bold red]")


async def check_jti(jti : str, session : AsyncSession):

    blacklisted_token = await session.get(BlackList, jti)

    if blacklisted_token:
        print(f"[bold red]Token with jti {jti} is blacklisted.[/bold red]")
        return True
    else:
        print(f"[bold green]Token with jti {jti} is valid.[/bold green]")
        return False