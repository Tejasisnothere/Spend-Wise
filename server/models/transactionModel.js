const {model, Schema} = require("mongoose");

const transactionSchema = new Schema({
    name: {
        type: String,
        required: true,
    },
    amount: {
        type: Number,
        required: true,
    },
    type: {
        type: String,
        required: true,
    },
    createdBy: {
        type: Schema.Types.ObjectId,
        ref: "User",
        required: true,
    },
    paymentStatus: {
        type: String,
        required: true,
        default: "unpaid"
    },
    dueDate: {
        type: Date,
        default: Date.now,
        required: true,
    }
}, {timestamps: true});

const Transaction = model("Transaction", transactionSchema);

module.exports = Transaction;