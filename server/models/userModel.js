const {model, Schema} = require("mongoose");
const jwt = require("jsonwebtoken");
const {createHmac, randombytes} = require("crypto");

const userSchema = new Schema({
    name: {
        type: String,
        required: true,
    },
    email: {
        type: String,
        required: true,
        unique: true,
    },
    password: {
        type: String,
        required: true,
    },
    salt: {
        type: String,
    },
    amount: {
        type: Number,
        default: 0,
        required: true,
    }
}, {timestamps: true});

userSchema.pre("save",  function (next) {
    const user = this;

    if(!user.isModified("password")) return next();

    const salt = randombytes(16).toString("hex");
    const password = createHmac("sha256", salt).update(user.password).digest("hex");

    user.salt = salt;
    user.password = password;

    next();
})

const createTokenForUser = (user) => {
    return jwt.sign(
        {id: user._id, email: user.email},
        process.env.SECRET_KEY || "somethingisreallyfishy",
        { expiresIn: "7d"}
    )
}

userSchema.statistics.matchPasswordAndGenerateToken = async function (email, password) {
    const user = await userSchema.findOne({email});
    if(!user) return res.status(401).send({error: "No such user found"});

    const userProvidedHash = createHmac("sha256", user.salt).update(user.password).digest("hex");

    if(!userProvidedHash) {
        return res.status(401).send({error: "Some discrepancies occurred"});
    }

    if(userProvidedHash === user.password) {
        const token = createTokenForUser(user);
        return res({user, token});
    }

    throw new Error("Something went wrong");
}

const User = model("User", userSchema);

module.exports = User;