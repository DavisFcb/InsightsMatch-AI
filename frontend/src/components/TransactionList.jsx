import React from 'react';
import { ArrowUpCircle, ArrowDownCircle } from 'lucide-react';
import { formatCurrency, formatTime, getTransactionColor, getTransactionIcon } from '../utils/formatters';

const TransactionItem = ({ transaction }) => {
  // Backend uses 'income'/'expense', not 'credit'/'debit'
  const isIncome = transaction.transaction_type === 'income';
  const amount = Math.abs(parseFloat(transaction.amount || '0'));

  return (
    <div className="border-b last:border-b-0 py-3 hover:bg-gray-50 transition-colors">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3 flex-1">
          <div className={`p-2 rounded-full ${isIncome ? 'bg-green-100' : 'bg-red-100'}`}>
            {isIncome ? (
              <ArrowUpCircle className="w-5 h-5 text-green-600" />
            ) : (
              <ArrowDownCircle className="w-5 h-5 text-red-600" />
            )}
          </div>
          
          <div className="flex-1 min-w-0">
            <div className="flex items-center gap-2">
              <p className="font-medium text-sm truncate">{transaction.category}</p>
              <span className={`text-xs px-2 py-0.5 rounded ${isIncome ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'}`}>
                {transaction.transaction_type}
              </span>
            </div>
            <p className="text-xs text-gray-500 truncate">{transaction.merchant || transaction.description}</p>
          </div>
        </div>
        
        <div className="text-right ml-4">
          <p className={`font-semibold ${getTransactionColor(transaction.transaction_type)}`}>
            {isIncome ? '+' : '-'}{formatCurrency(amount)}
          </p>
          <p className="text-xs text-gray-500">{formatTime(transaction.timestamp)}</p>
        </div>
      </div>
    </div>
  );
};

const TransactionList = ({ transactions, isLoading, title = "Recent Transactions", maxHeight = "400px" }) => {
  if (isLoading) {
    return (
      <div className="bg-white border rounded-lg p-6 shadow-sm">
        <h3 className="text-lg font-semibold mb-4">{title}</h3>
        <div className="space-y-3">
          {[...Array(5)].map((_, i) => (
            <div key={i} className="border-b py-3 animate-pulse">
              <div className="flex items-center gap-3">
                <div className="w-9 h-9 bg-gray-200 rounded-full"></div>
                <div className="flex-1">
                  <div className="h-4 bg-gray-200 rounded w-1/3 mb-2"></div>
                  <div className="h-3 bg-gray-200 rounded w-1/2"></div>
                </div>
                <div className="h-4 bg-gray-200 rounded w-20"></div>
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (!transactions || transactions.length === 0) {
    return (
      <div className="bg-white border rounded-lg p-6 shadow-sm">
        <h3 className="text-lg font-semibold mb-4">{title}</h3>
        <div className="text-center py-8 text-gray-400">
          <p>No transactions yet</p>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white border rounded-lg p-6 shadow-sm">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold">{title}</h3>
        <span className="text-sm text-gray-500">{transactions.length} transactions</span>
      </div>
      
      <div style={{ maxHeight, overflowY: 'auto' }}>
        {transactions.map((transaction) => (
          <TransactionItem key={transaction.id} transaction={transaction} />
        ))}
      </div>
    </div>
  );
};

export default TransactionList;
