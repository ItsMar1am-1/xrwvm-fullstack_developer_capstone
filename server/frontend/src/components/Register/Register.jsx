import React, { useState } from 'react';
import Header from '../Header/Header';
import './Register.css';

const Register = () => {
    const [userName, setUserName] = useState('');
    const [firstName, setFirstName] = useState('');
    const [lastName, setLastName] = useState('');
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');

    const register = async (e) => {
        e.preventDefault();

        const res = await fetch('/djangoapp/register', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                userName,
                firstName,
                lastName,
                email,
                password
            })
        });

        const data = await res.json();

        if (data.status === 'Authenticated') {
            sessionStorage.setItem('username', userName);
            sessionStorage.setItem('firstname', firstName);
            sessionStorage.setItem('lastname', lastName);
            window.location.href = '/';
        } else {
            alert(data.status);
        }
    };

    return (
        <div>
            <Header />
            <div className="container mt-4">
                <h1>Sign Up</h1>

                <form onSubmit={register}>
                    <label>Username</label>
                    <input className="form-control mb-3"
                        type="text"
                        required
                        value={userName}
                        onChange={e => setUserName(e.target.value)}
                    />

                    <label>First Name</label>
                    <input className="form-control mb-3"
                        type="text"
                        required
                        value={firstName}
                        onChange={e => setFirstName(e.target.value)}
                    />

                    <label>Last Name</label>
                    <input className="form-control mb-3"
                        type="text"
                        required
                        value={lastName}
                        onChange={e => setLastName(e.target.value)}
                    />

                    <label>Email</label>
                    <input className="form-control mb-3"
                        type="email"
                        required
                        value={email}
                        onChange={e => setEmail(e.target.value)}
                    />

                    <label>Password</label>
                    <input className="form-control mb-3"
                        type="password"
                        minLength={8}
                        required
                        value={password}
                        onChange={e => setPassword(e.target.value)}
                    />

                    <button className="btn btn-primary"
                            type="submit">
                        Register
                    </button>
                </form>
            </div>
        </div>
    );
};

export default Register;
