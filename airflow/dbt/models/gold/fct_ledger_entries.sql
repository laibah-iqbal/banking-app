{{ config(
    unique_key='id'
) }}

-- One row per ledger posting: the most detailed financial record, and the core
-- fact of the gold layer. Every transaction posts two or more entries (double
-- entry), so this is a finer grain than transactions.
--
-- Incremental: each run picks up every silver ledger row merged since this
-- table was last built, using silver's loaded_at. A silver replay or a late
-- bronze file then flows through here with no date logic of its own.

with ledger as (
    select *
    from {{ ref('ledger_entries') }}
    {% if is_incremental() %}
    where loaded_at > (select coalesce(max(loaded_at), timestamp '1900-01-01') from {{ this }})
    {% endif %}
)

select l.id
    , cast(l.transaction_id as uuid) as transaction_id
    -- Entries booked against an IBAN this bank doesn't hold (a transfer out) get
    -- the shared external-account id, so joins to dim_accounts never drop them.
    , coalesce(a.id, {{ external_account_id() }}) as account_id
    , l.account_iban
    , a.id is null as is_external_account
    , t.txn_type
    , t.currency
    , l.direction
    , l.amount
    , case when l.direction = 'C' then l.amount else -l.amount end as signed_amount
    , l.balance_after
    , l.created_at
    , cast(l.created_at as date) as entry_date
    , l.loaded_at
from ledger l
left join {{ ref('accounts') }} a on a.iban = l.account_iban
left join {{ ref('transactions') }} t on t.id = cast(l.transaction_id as uuid)
