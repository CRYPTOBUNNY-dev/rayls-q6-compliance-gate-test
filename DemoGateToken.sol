// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

/// @title CryptoBunny Rail Demo Gate (TEST ONLY)
/// @notice A throwaway teaching contract for the Rayls testnet. It is NOT a Rayls product,
/// NOT a security, has no value, and is not audited. It shows one idea: an issuer can gate
/// WHO MAY TRANSACT with plain contract code, while EVERYONE can still READ every balance,
/// transfer and attestation, because this is a public chain.
/// Rules:
///  - A wallet may send or receive only if it is attested, not revoked, not expired and not frozen.
///  - Revoking or expiring an attestation stops transfers but never stops redemption (burn):
///    an investor who loses eligibility can still exit.
///  - A freeze is an enforcement action: it stops transfers AND redemption for that wallet.
contract DemoGateToken {
    string public constant name = "CryptoBunny Rail Demo Gate (TEST ONLY)";
    string public constant symbol = "CBGATE-TEST";
    uint8 public constant decimals = 18;
    string public constant notice = "Test-only demo on Rayls testnet. No value. Not a Rayls product. Not investment, not a security.";

    // Reason codes returned by check() and carried in the revert error.
    uint8 public constant OK = 0;
    uint8 public constant NOT_ATTESTED = 1;
    uint8 public constant REVOKED = 2;
    uint8 public constant EXPIRED = 3;
    uint8 public constant FROZEN = 4;

    struct Attestation {
        bytes32 subject;      // opaque id, no personal data
        uint8 level;          // e.g. investor tier
        bytes2 jurisdiction;  // ISO 3166-1 alpha-2, e.g. "BR"
        uint64 expiresAt;     // 0 = no expiry
        bool revoked;
        bool exists;
    }

    address public immutable issuer;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => Attestation) public attestationOf;
    mapping(address => bool) public frozen;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Attested(address indexed wallet, bytes32 indexed subject, uint8 level, bytes2 jurisdiction, uint64 expiresAt);
    event Revoked(address indexed wallet, bytes32 indexed subject);
    event FreezeSet(address indexed wallet, bool frozen);
    event Redeemed(address indexed wallet, uint256 value);

    error NotIssuer();
    error TransferBlocked(address from, address to, uint8 fromReason, uint8 toReason);
    error RedeemBlocked(address wallet, uint8 reason);
    error InsufficientBalance();

    modifier onlyIssuer() {
        if (msg.sender != issuer) revert NotIssuer();
        _;
    }

    constructor() {
        issuer = msg.sender;
    }

    // ---- issuer controls (who may transact) ----
    function attest(address wallet, bytes32 subject, uint8 level, bytes2 jurisdiction, uint64 expiresAt) external onlyIssuer {
        attestationOf[wallet] = Attestation(subject, level, jurisdiction, expiresAt, false, true);
        emit Attested(wallet, subject, level, jurisdiction, expiresAt);
    }

    function revoke(address wallet) external onlyIssuer {
        attestationOf[wallet].revoked = true;
        emit Revoked(wallet, attestationOf[wallet].subject);
    }

    function setFrozen(address wallet, bool isFrozen) external onlyIssuer {
        frozen[wallet] = isFrozen;
        emit FreezeSet(wallet, isFrozen);
    }

    function mint(address to, uint256 value) external onlyIssuer {
        uint8 r = check(to);
        if (r != OK) revert TransferBlocked(address(0), to, OK, r);
        totalSupply += value;
        balanceOf[to] += value;
        emit Transfer(address(0), to, value);
    }

    // ---- the gate ----
    function check(address wallet) public view returns (uint8) {
        if (frozen[wallet]) return FROZEN;
        Attestation memory a = attestationOf[wallet];
        if (!a.exists) return NOT_ATTESTED;
        if (a.revoked) return REVOKED;
        if (a.expiresAt != 0 && block.timestamp > a.expiresAt) return EXPIRED;
        return OK;
    }

    function canTransfer(address from, address to) public view returns (bool ok, uint8 fromReason, uint8 toReason) {
        fromReason = check(from);
        toReason = check(to);
        ok = fromReason == OK && toReason == OK;
    }

    // ---- ERC-20 ----
    function transfer(address to, uint256 value) external returns (bool) {
        _transfer(msg.sender, to, value);
        return true;
    }

    function approve(address spender, uint256 value) external returns (bool) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }

    function transferFrom(address from, address to, uint256 value) external returns (bool) {
        uint256 a = allowance[from][msg.sender];
        if (a != type(uint256).max) allowance[from][msg.sender] = a - value;
        _transfer(from, to, value);
        return true;
    }

    // ---- exit: redemption is never gated by eligibility, only by an enforcement freeze ----
    function redeem(uint256 value) external {
        if (frozen[msg.sender]) revert RedeemBlocked(msg.sender, FROZEN);
        if (balanceOf[msg.sender] < value) revert InsufficientBalance();
        balanceOf[msg.sender] -= value;
        totalSupply -= value;
        emit Transfer(msg.sender, address(0), value);
        emit Redeemed(msg.sender, value);
    }

    function _transfer(address from, address to, uint256 value) internal {
        (bool ok, uint8 fr, uint8 tr) = canTransfer(from, to);
        if (!ok) revert TransferBlocked(from, to, fr, tr);
        if (balanceOf[from] < value) revert InsufficientBalance();
        balanceOf[from] -= value;
        balanceOf[to] += value;
        emit Transfer(from, to, value);
    }
}
