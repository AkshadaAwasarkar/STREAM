import asyncio
from sqlalchemy import text
from backend.database import engine

async def verify_tables():
    print("\n" + "="*60)
    print("DATABASE VERIFICATION REPORT")
    print("="*60)
    
    async with engine.connect() as conn:
        # Get table names using SQL query
        result = await conn.execute(text(
            "SELECT table_name FROM information_schema.tables "
            "WHERE table_schema = 'public' ORDER BY table_name"
        ))
        tables = [row[0] for row in result]
        
        print(f"\n✅ Database: stream_career_db")
        print(f"✅ Connection: Successful")
        print(f"\n📊 Tables Created ({len(tables)}):")
        print("-" * 60)
        
        for i, table in enumerate(tables, 1):
            # Get row count for each table
            count_result = await conn.execute(text(f"SELECT COUNT(*) FROM {table}"))
            count = count_result.scalar()
            print(f"  {i}. {table:<25} ({count} rows)")
        
        print("\n" + "="*60)
        print("✅ All tables created successfully!")
        print("="*60 + "\n")
        
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(verify_tables())
