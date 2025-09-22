const User = require("../models/userModel");

const handleUserSignup = async (req, res) => {
    try{
        const {name, email, password, amount} = req.body;
        if(!name || !email || !password || !amount){
            return res.status(400).send({error: "Missing credentials"});
        }
        const user = new User({
            name,
            email,
            password,
            amount,
        })
        await user.save();
        return res.status(200).json({
            message: "User created successfully",
            user: {
                id: user._id,
                name: user.name,
                email: user.email
            }
        });
    }catch(err){
        return res.status(500).send({error: err});
    }
}

const handleUserLogin = async (req, res) => {
    try{
        const {email, password} = req.body;
        if(!email || !password){
            return res.status(400).send({error: "Missing credentials"});
        }
        const {user, token} = await User.matchPasswordAndGenerateToken({email, password});
        return res.json({
            message: "User login successful",
            token,
            user: {
                user: {
                    id: user._id,
                    name: user.name,
                    email: user.email,
                },
            }
        })
    }catch(err){
        return res.status(500).send({error: err});
    }
}

const handleUserLogout = async (req, res) => {
    // Handle later cause don't really care about the web app as of now
}

const handleUpdateUser = async (req, res) => {
    try{
        const {name, email} = req.body;
        if(!name || !email) {
            return res.status(400).send({error: "Missing credentials"});
        }
        const user = await User.findById(id);
        if(!user){
            return res.status(401).send({error: "User not found"});
        }
        user.name = name;
        user.email = email;
        await user.save();
        return res.status(200).json({message: "User updated successfully"});
    }catch(err){
        return res.status(500).send({error: err});
    }
}

const handleDeleteUser = async (req, res) => {
    try{
        const {id} = req.body;
        if(!id){
            return res.status(401).send({error: "Missing credentials"});
        }
        const user = await User.findByIdAndDelete(id);
        if(!user){
            return res.status(401).send({error: "User not found"});
        }
        return res.status(200).json({message: "User deleted successfully"});
    }catch(err){
        return res.status(500).send({error: err});
    }
}

module.exports = {
    handleUserSignup,
    handleUserLogin,
    handleUserLogout,
    handleUpdateUser,
    handleDeleteUser,
}