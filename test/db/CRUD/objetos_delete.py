from fastapi import HTTPException
import database as db
from database import Router



@Router.delete("/objetos/{id}", status_code=204)
async def delete_objeto(id: int):
    async with db.pool.acquire() as conn:
        deletion = await conn.execute(
            """
            DELETE FROM public.objetos WHERE id = $1; 
            """, id)
        
        if deletion == "DELETE 0":
            raise HTTPException(status_code=404, detail="Objeto no encontrado")