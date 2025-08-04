from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionMaker


SQLALCHEMY_DATABASE="fasdffffffffffffffffffffffffffffklasdfkjl;asdfjks"
engine = create_engine(SQLALCHEMY_DATABASE,connect_args=connect_args) 

Base=declarative_base() 