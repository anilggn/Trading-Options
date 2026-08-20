# Database Design

## Entity Model
Core entities include User, UserProfile, Broker, BrokerAccount, ImportBatch, RawTransaction, NormalizedTransaction, Order, Trade, TradeLeg, Position, Instrument, InstrumentMaster, Strategy, StrategyRule, TradeTag, TradeNote, JournalEntry, MarketSnapshot, RiskSnapshot, PortfolioSnapshot, MutualFundHolding, MutualFundTransaction, TaxRule, TaxCalculation, DailySummary, WeeklySummary, MonthlySummary, QuarterlySummary, AIInsight, BehaviourScore, UserPreference, AuditLog, and DataDeletionRequest.

## Relationships
Users own profiles, broker accounts, strategies, trades, journals, preferences, imports, snapshots, tax calculations, and deletion requests. Brokers are reference data. Broker accounts belong to a user and broker. Import batches contain raw transactions and normalized transactions. Trades contain trade legs and journal entries. Instruments connect transactions, orders, trades, positions, and analytics.

## Indexing Strategy
Use UUID primary keys and indexes for common filters: user/date, user/broker/account, instrument/date, strategy/date, import batch status, transaction duplicate hashes, trade close timestamps, and summary period keys. Unique constraints protect user email, broker code, account aliases per user, and duplicate transaction hashes per broker account.

## Data Retention
User financial records are retained until the user deletes selected data, deletes all data, or deletes the account. Audit logs retain security-relevant events for a configurable period in commercial deployments.

## Data Deletion Strategy
Deletion requests are auditable. Selected-data deletion supports date range, broker, account, import batch, trades, and journal entries. Permanent deletion requires explicit confirmation and cascades user-owned data while preserving anonymized operational audit events only where legally appropriate.

## Audit Requirements
Audit logs capture authentication events, imports, rollbacks, exports, settings changes, deletion requests, and administrative security events. Each audit entry records actor, action, entity type, entity ID, timestamp, IP/user-agent when available, and structured metadata.
