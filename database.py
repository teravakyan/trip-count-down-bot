"""
Database module for storing trip information
"""

import sqlite3
from datetime import datetime
from typing import Optional, Dict
import logging

logger = logging.getLogger(__name__)


class Database:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Create a database connection"""
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        """Initialize the database schema"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create trips table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS trips (
                chat_id INTEGER PRIMARY KEY,
                destination TEXT NOT NULL,
                trip_date TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        ''')
        
        # Create posted_facts table to track which facts have been posted
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS posted_facts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                chat_id INTEGER,
                fact TEXT NOT NULL,
                posted_at TEXT NOT NULL,
                FOREIGN KEY (chat_id) REFERENCES trips (chat_id)
            )
        ''')
        
        # Create posted_images table to track which image IDs have been used
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS posted_images (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                chat_id INTEGER,
                image_id TEXT NOT NULL,
                image_url TEXT NOT NULL,
                posted_at TEXT NOT NULL,
                FOREIGN KEY (chat_id) REFERENCES trips (chat_id)
            )
        ''')
        
        conn.commit()
        conn.close()
        logger.info("Database initialized successfully")
    
    def set_trip(self, chat_id: int, destination: str = None, trip_date: str = None):
        """Set or update trip information for a chat"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        # Check if trip exists
        cursor.execute('SELECT * FROM trips WHERE chat_id = ?', (chat_id,))
        existing = cursor.fetchone()
        
        if existing:
            # Update existing trip
            updates = []
            params = []
            
            if destination is not None:
                updates.append('destination = ?')
                params.append(destination)
            
            if trip_date is not None:
                updates.append('trip_date = ?')
                params.append(trip_date)
            
            if updates:
                updates.append('updated_at = ?')
                params.append(now)
                params.append(chat_id)
                
                query = f"UPDATE trips SET {', '.join(updates)} WHERE chat_id = ?"
                cursor.execute(query, params)
        else:
            # Insert new trip
            cursor.execute('''
                INSERT INTO trips (chat_id, destination, trip_date, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?)
            ''', (chat_id, destination or '', trip_date or '', now, now))
        
        conn.commit()
        conn.close()
        logger.info(f"Trip updated for chat {chat_id}")
    
    def get_trip(self, chat_id: int) -> Optional[Dict]:
        """Get trip information for a chat"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM trips WHERE chat_id = ?', (chat_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'chat_id': row[0],
                'destination': row[1],
                'trip_date': row[2],
                'created_at': row[3],
                'updated_at': row[4]
            }
        return None
    
    def get_all_trips(self):
        """Get all trips"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM trips')
        rows = cursor.fetchall()
        conn.close()
        
        trips = []
        for row in rows:
            trips.append({
                'chat_id': row[0],
                'destination': row[1],
                'trip_date': row[2],
                'created_at': row[3],
                'updated_at': row[4]
            })
        return trips
    
    def delete_trip(self, chat_id: int):
        """Delete trip information for a chat"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Delete related records first
        cursor.execute('DELETE FROM posted_facts WHERE chat_id = ?', (chat_id,))
        cursor.execute('DELETE FROM posted_images WHERE chat_id = ?', (chat_id,))
        cursor.execute('DELETE FROM trips WHERE chat_id = ?', (chat_id,))
        
        conn.commit()
        conn.close()
        logger.info(f"Trip deleted for chat {chat_id}")
    
    def add_posted_fact(self, chat_id: int, fact: str):
        """Record a posted fact"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO posted_facts (chat_id, fact, posted_at)
            VALUES (?, ?, ?)
        ''', (chat_id, fact, datetime.now().isoformat()))
        
        conn.commit()
        conn.close()
    
    def add_posted_image(self, chat_id: int, image_id: str, image_url: str):
        """Record a posted image"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO posted_images (chat_id, image_id, image_url, posted_at)
            VALUES (?, ?, ?, ?)
        ''', (chat_id, image_id, image_url, datetime.now().isoformat()))
        
        conn.commit()
        conn.close()
    
    def get_posted_image_ids(self, chat_id: int):
        """Get list of already posted image IDs for a chat"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT image_id FROM posted_images WHERE chat_id = ?', (chat_id,))
        rows = cursor.fetchall()
        conn.close()
        
        return [row[0] for row in rows]

