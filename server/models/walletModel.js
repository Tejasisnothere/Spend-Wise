const {model, Schema} = require("mongoose");

const walletSchema = new Schema({
    createdBy: {
        type: Schema.Types.ObjectId,
        ref: "User",
        required: true
    },
    amount: {
        type: Number,
        required: true,
        default: 0
    }
})

const Wallet = model("Wallet", walletSchema);

module.exports = Wallet;