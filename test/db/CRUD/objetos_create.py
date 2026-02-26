from pydantic import BaseModel, EmailStr
import database as db
from database import Router


class ObjetoCreate(BaseModel):
    nombre: str
    cantidad: int

@Router.post("/objeto", status_code=201)
async def create_objeto(objeto: ObjetoCreate):
    async with db.pool.acquire() as conn:
        row = await conn.fetchrow(
            """
            INSERT INTO public.objetos (nombre, cantidad)
            VALUES ($1, $2)
            RETURNING id, nombre, cantidad;
            """, objeto.nombre, objeto.cantidad)

        return dict(row)