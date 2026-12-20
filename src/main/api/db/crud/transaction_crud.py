from sqlalchemy.orm import Session

from src.main.api.db.models.transaction_table import TransactionTable as Transaction


class TransactionCrud:
    @staticmethod
    def get_transaction_by_id(db: Session, to_account_id: int) -> Transaction| None:
        return db.query(Transaction).filter_by(to_account_id=to_account_id).first()