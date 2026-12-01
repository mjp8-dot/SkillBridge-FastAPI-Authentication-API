from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.services.sessions import create_table
from rich import print

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code
    print("[yellow]Starting up...[/yellow]")

    print("[yellow]Creating database tables...[/yellow]")

    await create_table()

    print("[green]Database tables created successfully![/green]")

    yield

    # Shutdown code
    print("[yellow]Shutting down...[/yellow]")