const {model, Schema} = require("mongoose");

const logSchema = new Schema({
    logOf: {
        type: Schema.Types.ObjectId,
        ref: "Transaction",
        required: true,
    },
    LogUser: {
        type: Schema.Types.ObjectId,
        ref: "User",
        required: true,
    }
}, {timestamps: true});

const Log = model("Log", logSchema);

module.exports = Log;